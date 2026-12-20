import numpy as np
import matplotlib.pyplot as plt
import streamlit as st

st.set_page_config(
    page_title="수중 음파 간섭 시뮬레이터",
    page_icon="🌊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# 다크 오션 테마 스타일
st.markdown(
    """
    <style>
        .stApp {
            background: radial-gradient(circle at 50% 0%, #0d3b66 0%, #06182b 55%, #030c17 100%);
            color: #e6f1ff;
        }
        [data-testid="stSidebar"] {
            background: rgba(7, 25, 46, 0.92);
            border-right: 1px solid rgba(100, 190, 255, 0.18);
        }
        .hero-card {
            background: linear-gradient(135deg, rgba(11, 41, 74, 0.88), rgba(5, 20, 38, 0.92));
            border: 1px solid rgba(125, 211, 252, 0.25);
            border-radius: 16px;
            padding: 18px 22px;
            margin-bottom: 16px;
            box-shadow: 0 12px 32px rgba(0, 0, 0, 0.35);
        }
        .glass-card {
            background: rgba(8, 29, 54, 0.82);
            border: 1px solid rgba(125, 211, 252, 0.22);
            border-radius: 14px;
            padding: 16px 18px;
            margin-bottom: 14px;
        }
        .badge-constructive {
            display: inline-block;
            padding: 4px 12px;
            border-radius: 999px;
            background: rgba(16, 185, 129, 0.22);
            border: 1px solid rgba(52, 211, 153, 0.6);
            color: #6ee7b7;
            font-weight: 700;
        }
        .badge-destructive {
            display: inline-block;
            padding: 4px 12px;
            border-radius: 999px;
            background: rgba(239, 68, 68, 0.22);
            border: 1px solid rgba(248, 113, 113, 0.6);
            color: #fca5a5;
            font-weight: 700;
        }
        .badge-partial {
            display: inline-block;
            padding: 4px 12px;
            border-radius: 999px;
            background: rgba(56, 189, 248, 0.22);
            border: 1px solid rgba(125, 211, 252, 0.6);
            color: #7dd3fc;
            font-weight: 700;
        }
        .metric-big {
            font-size: 28px;
            font-weight: 800;
            color: #38bdf8;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# 상단 헤더
h_left, h_right = st.columns([4, 1.4])
with h_left:
    st.markdown(
        """
        <div class="hero-card">
            <div style="font-size:28px;font-weight:800;letter-spacing:-0.5px;">🌊 수중 음파 간섭 시뮬레이터</div>
            <div style="color:#93c5fd;font-size:14px;margin-top:4px;">
                대구·성대 참고 대역 기반 교육용 단일 사인파 모델 · 직접파와 반사파의 경로 차이에 따른 간섭 시각화
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
with h_right:
    st.markdown("<div style='height:10px;'></div>", unsafe_allow_html=True)
    st.link_button("GitHub 저장소", "https://github.com/kimhye5799-droid/marine-fish-wave-simulator", use_container_width=True)
    with st.popover("프로젝트 소개", use_container_width=True):
        st.write("고등 물리 탐구 보고서용 교육용 시뮬레이터입니다.")
        st.write("- 대구: 0.1~0.5 kHz (참고용)")
        st.write("- 성대: 0.1~0.8 kHz (참고용)")
        st.write("- 참조기: 원문 수치 확인 후 추가 예정")
        st.write("- 실제 어류 발성음 전체를 재현하지 않습니다.")

# 사이드바 설정 패널
with st.sidebar:
    st.markdown("### ⚙️ 설정 패널")
    species = st.selectbox("어종 프리셋", ["대구", "성대", "사용자 직접 입력"])
    presets = {
        "대구": (100, 500, 300, "주요 음향 에너지 대역: 0.1~0.5 kHz"),
        "성대": (100, 800, 400, "주요 음향 에너지 대역: 0.1~0.8 kHz"),
        "사용자 직접 입력": (20, 2000, 500, "가상 실험용 임의 주파수"),
    }
    f_min, f_max, f_default, band_text = presets[species]
    st.caption(f"참고 대역: {band_text}")

    freq = st.slider("주파수 f (Hz)", min_value=f_min, max_value=f_max, value=f_default, step=10)
    amp_in = st.slider("진폭 A", min_value=0.2, max_value=2.0, value=1.0, step=0.1)
    delta_r = st.slider("경로 차이 Δr (m)", min_value=0.0, max_value=30.0, value=5.0, step=0.1)
    depth = st.slider("수심 (m)", min_value=10, max_value=300, value=100, step=10)
    v = st.number_input("수중 음속 v (m/s)", min_value=1400.0, max_value=1600.0, value=1500.0, step=10.0)
    boundary = st.selectbox("반사면 선택", ["해저면 (위상 반전 π rad)", "수면/경계 가정 (0 rad)"])

    st.markdown("---")
    st.markdown(
        """
        <div class="glass-card" style="font-size:13px;line-height:1.6;">
            <div style="font-weight:700;color:#7dd3fc;margin-bottom:6px;">ℹ️ 핵심 개념</div>
            • <b>보강 간섭</b>: 같은 위상으로 만나 진폭 증가<br>
            • <b>상쇄 간섭</b>: 반대 위상으로 만나 진폭 감소<br>
            • 에너지 ∝ 진폭² (단일 사인파 근사)
        </div>
        """,
        unsafe_allow_html=True,
    )

# 물리 계산
phi_refl = np.pi if boundary.startswith("해저면") else 0.0
wavelength = v / freq
ratio = delta_r / wavelength
delta_phi_raw = (2 * np.pi * delta_r / wavelength) + phi_refl
delta_phi_wrapped = delta_phi_raw % (2 * np.pi)
amp_total = 2 * amp_in * abs(np.cos(delta_phi_raw / 2.0))

dist_to_peak = min(delta_phi_wrapped, 2 * np.pi - delta_phi_wrapped)
if dist_to_peak < 0.25:
    kind = "보강 간섭"
    badge_cls = "badge-constructive"
    desc = "두 파동이 같은 위상에 가깝게 만나 합성 진폭이 커졌습니다."
elif abs(delta_phi_wrapped - np.pi) < 0.25:
    kind = "상쇄 간섭"
    badge_cls = "badge-destructive"
    desc = "두 파동이 반대 위상에 가깝게 만나 합성 진폭이 작아졌습니다."
else:
    kind = "부분 간섭"
    badge_cls = "badge-partial"
    desc = "보강과 상쇄 사이의 중간 간섭 상태입니다."

# 1. 파동 전달 경로 (SVG 다이어그램)
st.markdown('<div class="glass-card">', unsafe_allow_html=True)
st.markdown("### 〰️ 파동 전달 경로")
st.markdown(
    f"""
    <svg viewBox="0 0 960 220" width="100%" style="border-radius:10px;background:linear-gradient(180deg,#0b4f6c 0%,#062c43 55%,#1b262c 100%);">
        <line x1="0" y1="24" x2="960" y2="24" stroke="#7dd3fc" stroke-opacity="0.45" stroke-width="2"/>
        <text x="16" y="17" fill="#bae6fd" font-size="12">Surface</text>
        <text x="865" y="208" fill="#cbd5e1" font-size="12">Depth: {depth} m</text>
        <!-- Source -->
        <circle cx="110" cy="95" r="14" fill="#38bdf8" fill-opacity="0.25" stroke="#7dd3fc" stroke-width="2"/>
        <circle cx="110" cy="95" r="6" fill="#e0f2fe"/>
        <text x="72" y="132" fill="#e0f2fe" font-size="13" font-weight="bold">Source ({species})</text>
        <!-- Receiver -->
        <circle cx="845" cy="95" r="9" fill="#f8fafc"/>
        <text x="808" y="125" fill="#e0f2fe" font-size="13" font-weight="bold">Receiver</text>
        <!-- Direct wave -->
        <line x1="124" y1="95" x2="836" y2="95" stroke="#f8fafc" stroke-width="2.5"/>
        <rect x="440" y="68" width="90" height="22" rx="6" fill="#0f172a" stroke="#7dd3fc"/>
        <text x="454" y="83" fill="#e0f2fe" font-size="12">Direct</text>
        <!-- Reflected wave -->
        <polyline points="122,102 480,192 838,102" fill="none" stroke="#f8fafc" stroke-width="2" stroke-dasharray="7,6"/>
        <rect x="430" y="156" width="110" height="22" rx="6" fill="#0f172a" stroke="#fbbf24"/>
        <text x="442" y="171" fill="#fde68a" font-size="12">Reflected (Δr={delta_r:.1f}m)</text>
    </svg>
    """,
    unsafe_allow_html=True,
)
st.markdown("</div>", unsafe_allow_html=True)

# 2. 파형 그래프 (영문 라벨로 폰트 깨짐 방지)
st.markdown('<div class="glass-card">', unsafe_allow_html=True)
st.markdown("### 📊 파형 그래프 (Direct / Reflected / Superposition)")
plt.rcParams["figure.facecolor"] = "#081d36"
plt.rcParams["axes.facecolor"] = "#07192e"

x = np.linspace(0, 2.0, 600)
k = 2 * np.pi / wavelength
y_dir = amp_in * np.sin(k * x)
y_ref = amp_in * np.sin(k * x - (2 * np.pi * delta_r / wavelength) - phi_refl)
y_sum = y_dir + y_ref

fig, ax = plt.subplots(figsize=(10, 3.3))
ax.plot(x, y_dir, color="#38bdf8", linewidth=1.8, label="Direct")
ax.plot(x, y_ref, color="#fb923c", linestyle="--", linewidth=1.8, label="Reflected")
ax.plot(x, y_sum, color="#4ade80", linestyle="-.", linewidth=2.2, label="Sum")
ax.set_xlabel("Distance x (m)", color="#cbd5e1")
ax.set_ylabel("Amplitude", color="#cbd5e1")
ax.tick_params(colors="#cbd5e1")
ax.grid(True, color="#1e3a5f", alpha=0.5)
for spine in ax.spines.values():
    spine.set_color("#334155")
ax.legend(facecolor="#0b294a", edgecolor="#38bdf8", labelcolor="#e2e8f0", loc="upper right")
st.pyplot(fig, use_container_width=True)
st.markdown("</div>", unsafe_allow_html=True)

# 3. 하단 결과 & 에너지 분포
b_left, b_right = st.columns([1.35, 1])
with b_left:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown("### ⚡ 간섭 결과")
    m1, m2, m3 = st.columns(3)
    m1.markdown(f"<div style='color:#93c5fd;font-size:12px;'>합성 진폭</div><div class='metric-big'>{amp_total:.2f}</div>", unsafe_allow_html=True)
    m2.markdown(f"<div style='color:#93c5fd;font-size:12px;'>파장 λ</div><div class='metric-big'>{wavelength:.2f} m</div>", unsafe_allow_html=True)
    m3.markdown(f"<div style='color:#93c5fd;font-size:12px;'>Δr / λ</div><div class='metric-big'>{ratio:.2f}</div>", unsafe_allow_html=True)
    st.markdown(
        f"<div style='margin-top:12px;'>간섭 유형: <span class='{badge_cls}'>{kind}</span></div>"
        f"<div style='margin-top:8px;color:#cbd5e1;font-size:14px;'>💡 {desc} (Δφ = {delta_phi_wrapped:.2f} rad)</div>",
        unsafe_allow_html=True,
    )
    st.markdown("</div>", unsafe_allow_html=True)

with b_right:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown("### 🟦 에너지 분포 (∝ A²)")
    grid_x = np.linspace(0, 30, 200)
    energy = (2 * amp_in * np.abs(np.cos((np.pi * grid_x / wavelength) + phi_refl / 2.0))) ** 2
    fig2, ax2 = plt.subplots(figsize=(5.5, 2.0))
    im = ax2.imshow(energy[np.newaxis, :], aspect="auto", cmap="turbo", extent=[0, 30, 0, 1])
    ax2.axvline(delta_r, color="white", linestyle="--", linewidth=1.5)
    ax2.set_yticks([])
    ax2.set_xlabel("Delta r (m)", color="#cbd5e1")
    ax2.tick_params(colors="#cbd5e1")
    cbar = plt.colorbar(im, ax=ax2, fraction=0.04, pad=0.02)
    cbar.ax.tick_params(colors="#cbd5e1", labelsize=8)
    st.pyplot(fig2, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)
