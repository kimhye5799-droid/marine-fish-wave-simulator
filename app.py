import numpy as np
import matplotlib.pyplot as plt
import streamlit as st

st.set_page_config(page_title="해양 어류 수중 음파 간섭 시뮬레이터", layout="wide")
st.title("해양 어류별 수중 음파 간섭 시뮬레이터")
st.caption("참고 대역 기반 단일 사인파 교육용 모델 · 실제 발성음 전체를 재현하지 않음")

# 1. 입력 화면
with st.sidebar:
    st.header("1. 입력 조건")
    species = st.selectbox("어종 선택", ["대구", "성대", "사용자 직접 입력"])

    presets = {
        "대구": (100, 500, 300, "주요 음향 에너지 대역: 0.1~0.5 kHz (참고용)"),
        "성대": (100, 800, 400, "주요 음향 에너지 대역: 0.1~0.8 kHz (참고용)"),
        "사용자 직접 입력": (20, 2000, 300, "가상 실험용 주파수 입력"),
    }
    f_min, f_max, f_default, note = presets[species]
    st.info(note)

    freq = st.slider("단일 주파수 f (Hz)", min_value=f_min, max_value=f_max, value=f_default, step=10)
    v = st.number_input("수중 음속 v (m/s)", value=1500.0, step=10.0)
    delta_r = st.slider("경로차 Δr (m)", min_value=0.0, max_value=30.0, value=5.0, step=0.1)
    phase_flip = st.radio("반사 시 위상 변화", ["없음 (0 rad)", "반전 (π rad / 180°)"])

phi_refl = 0.0 if phase_flip.startswith("없음") else np.pi
wavelength = v / freq
delta_phi = (2 * np.pi * delta_r / wavelength) + phi_refl
ratio = delta_r / wavelength

# 간섭 상태 판별 (주기 2π 기준)
wrapped = delta_phi % (2 * np.pi)
if min(wrapped, 2 * np.pi - wrapped) < 0.25:
    state = "보강 간섭 (우세)"
elif abs(wrapped - np.pi) < 0.25:
    state = "상쇄 간섭 (우세)"
else:
    state = "부분 간섭 (중간 상태)"

A = 1.0
amp_total = 2 * A * abs(np.cos(delta_phi / 2.0))

# 2. 계산 화면
st.subheader("2. 물리량 계산")
c1, c2, c3, c4 = st.columns(4)
c1.metric("파장 λ = v/f", f"{wavelength:.2f} m")
c2.metric("경로차/파장 (Δr/λ)", f"{ratio:.2f}")
c3.metric("총 위상차 Δφ", f"{(delta_phi % (2*np.pi)):.2f} rad")
c4.metric("합성 진폭 (A=1 기준)", f"{amp_total:.2f}")

# 3. 그래프 화면
st.subheader("3. 파형 및 경로차별 진폭 그래프")
t_max = max(5.0 / freq, 0.02)
t = np.linspace(0, t_max, 1000)
omega = 2 * np.pi * freq

y_direct = A * np.sin(omega * t)
y_refl = A * np.sin(omega * t - (2 * np.pi * delta_r / wavelength) - phi_refl)
y_sum = y_direct + y_refl

col_g1, col_g2 = st.columns(2)
with col_g1:
    fig, ax = plt.subplots(figsize=(6, 3.5))
    ax.plot(t * 1000, y_direct, "--", label="직접파")
    ax.plot(t * 1000, y_refl, ":", label="반사파")
    ax.plot(t * 1000, y_sum, linewidth=2, label="합성파")
    ax.set_xlabel("시간 (ms)")
    ax.set_ylabel("상대 변위")
    ax.legend(loc="upper right", fontsize=8)
    ax.grid(True, alpha=0.3)
    st.pyplot(fig)

with col_g2:
    dr_grid = np.linspace(0, 30, 500)
    phi_grid = (2 * np.pi * dr_grid / wavelength) + phi_refl
    amp_grid = 2 * A * np.abs(np.cos(phi_grid / 2.0))
    fig2, ax2 = plt.subplots(figsize=(6, 3.5))
    ax2.plot(dr_grid, amp_grid, color="tab:purple")
    ax2.axvline(delta_r, color="tab:red", linestyle="--", label=f"현재 Δr={delta_r:.1f}m")
    ax2.set_xlabel("경로차 Δr (m)")
    ax2.set_ylabel("합성 진폭")
    ax2.legend(loc="upper right", fontsize=8)
    ax2.grid(True, alpha=0.3)
    st.pyplot(fig2)

# 4. 결과 해석
st.subheader("4. 결과 해석")
st.write(f"- **현재 간섭 상태:** **{state}** (참고 어종 선택: {species})")
st.write(f"- **파장과 경로차 관계:** 현재 주파수 {freq} Hz에서 파장은 {wavelength:.2f} m이며, 경로차 {delta_r:.1f} m는 파장의 {ratio:.2f}배에 해당합니다.")
st.write("- **주파수 변화 시 해석:** 주파수를 높이면 파장(v/f)이 짧아져 Δr 변화에 따른 보강·상쇄 주기가 더 촘촘해집니다.")
