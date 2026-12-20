import numpy as np
import matplotlib.pyplot as plt
import streamlit as st

st.set_page_config(
    page_title="수중 음파 간섭 시뮬레이터",
    page_icon="🌊",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
        .stApp {
            background: radial-gradient(circle at 50% 0%, #0d3b66 0%, #06182b 58%, #030c17 100%);
            color: #e6f1ff;
        }
        [data-testid="stSidebar"] {
            background: rgba(7, 25, 46, 0.94);
            border-right: 1px solid rgba(125, 211, 252, 0.2);
        }
        .hero-box {
            background: linear-gradient(135deg, rgba(11, 41, 74, 0.9), rgba(5, 20, 38, 0.95));
            border: 1px solid rgba(125, 211, 252, 0.28);
            border-radius: 16px;
            padding: 18px 22px;
            box-shadow: 0 12px 30px rgba(0, 0, 0, 0.35);
        }
        .section-title {
            font-size: 18px;
            font-weight: 700;
            color: #e0f2fe;
            margin: 14px 0 8px 0;
        }
        .kpi-card {
            background: rgba(8, 29, 54, 0.86);
            border: 1px solid rgba(125, 211, 252, 0.24);
            border-radius: 14px;
            padding: 14px 16px;
        }
        .kpi-label {
            color: #93c5fd;
            font-size: 12px;
            margin-bottom: 4px;
        }
        .kpi-value {
            color: #38bdf8;
            font-size: 26px;
            font-weight: 800;
            line-height: 1.15;
        }
        .badge {
            display: inline-block;
            padding: 4px 12px;
            border-radius: 999px;
            font-weight: 700;
            font-size: 13px;
        }
        .badge-pos {
            background: rgba(16, 185, 129, 0.22);
            border: 1px solid rgba(52, 211, 153, 0.65);
            color: #6ee7b7;
        }
        .badge-neg {
            background: rgba(239, 68, 68, 0.22);
            border: 1px solid rgba(248, 113, 113, 0.65);
            color: #fca5a5;
        }
        .badge-mid {
            background: rgba(56, 189, 248, 0.22);
            border: 1px solid rgba(125, 211, 252, 0.65);
            color: #7dd3fc;
        }
        .note-box {
            background: rgba(8, 29, 54, 0.78);
            border-left: 3px solid #38bdf8;
            border-radius: 8px;
            padding: 12px 14px;
            color: #dbeafe;
            font-size: 14px;
            line-height: 1.55;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# 상단 헤더
top_l, top_r = st.columns([4.2, 1.3])
with top_l:
    st.markdown(
        """
        <div class="hero-box">
            <div style="font-size:27px;font-weight:800;">🌊 수중 음파 간섭 시뮬레이터</div>
            <div style="color:#93c5fd;font-size:14px;margin-top:4px;">
                대구·성대 참고 대역 기반 교육용 단일 사인파 모델 · 직접파와 반사파의 경로 차이에 따른 간섭 시각화
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
with top_r:
    st.markdown("<div style='height:8px;'></div>", unsafe_allow_html=True)
    st.link_button(
        "GitHub 저장소",
        "https://github.com/kimhye5799-droid/marine-fish-wave-simulator",
        use_container_width=True,
    )
    with st.popover("프로젝트 소개", use_container_width=True):
        st.markdown("- **대구**: 0.1~0.5 kHz (참고용)")
        st.markdown("- **성대**: 0.1~0.8 kHz (참고용)")
        st.markdown("- **참조기**: 원문 수치 확인 후 추가 예정")
        st.markdown("- 실제 어류 발성음 전체를 재현하지 않습니다.")

# 사이드바 설정
with st.sidebar:
    st.markdown("### ⚙️ 설정 패널")
    species = st.selectbox("어종 프리셋", ["대구", "성대", "사용자 직접 입력"])
    presets = {
        "대구": (100, 500, 300, "0.1~0.5 kHz (참고용)"),
        "성대": (100, 800, 400, "0.1~0.8 kHz (참고용)"),
        "사용자 직접 입력": (20, 2000, 500, "가상 실험용 임의 주파수"),
    }
    f_min, f_max, f_default, band_desc = presets[species]
    st.caption(f"참고 대역: {band_desc}")

    freq = st.slider("주파수 f (Hz)", f_min, f_max, f_default, step=10)
    amp_in = st.slider("진폭 A", 0.2, 2.0, 1.0, step=0.1)
    delta_r_max = st.selectbox("경로차 탐색 범위 (m)", [15.0, 30.0, 50.0], index=1)
    delta_r = st.slider("경로 차이 Δr (m)", 0.0, float(delta_r_max), min(5.0, float(delta_r_max)), step=0.1)
    depth = st.slider("수심 (m)", 10, 300, 100, step=10)
    v = st.number_input("수중 음속 v (m/s)", 1400.0, 1600.0, 1500.0, step=10.0)
    boundary = st.selectbox("반사 위상 조건", ["동위상/경계 가정 (0 rad)", "위상 반전 (π rad)"])
    refl_decay = st.slider("반사파 감쇠 계수", 0.3, 1.0, 1.0, step=0.05)

    st.markdown("---")
    st.markdown(
        """
        <div class="note-box" style="font-size:12.5px;">
            <b>핵심 개념</b><br>
            • 보강 간섭: 위상차 ≈ 0 (mod 2π)<br>
            • 상쇄 간섭: 위상차 ≈ π (mod 2π)<br>
            • 에너지 비례: E ∝ A² (단일 사인파 근사)
        </div>
        """,
        unsafe_allow_html=True,
    )

# 물리 계산
phi_refl = np.pi if boundary.startswith("위상 반전") else 0.0
wavelength = v / freq
ratio = delta_r / wavelength
delta_phi = (2.0 * np.pi * delta_r / wavelength) + phi_refl
delta_phi_wrapped = float(delta_phi % (2.0 * np.pi))

# 감쇠를 반영한 합성 진폭 근사 (감쇠=1.0이면 2A|cos(Δφ/2)|)
a_dir = amp_in
a_ref = amp_in * refl_decay
amp_total = float(np.sqrt(a_dir**2 + a_ref**2 + 2.0 * a_dir * a_ref * np.cos(delta_phi)))
max_possible = a_dir + a_ref
energy_ratio = (amp_total / max_possible) ** 2 if max_possible > 0 else 0.0

dist_peak = min(delta_phi_wrapped, 2.0 * np.pi - delta_phi_wrapped)
if dist_peak < 0.25:
    kind, badge_cls = "보강 간섭", "badge-pos"
    interp = "직접파와 반사파가 같은 위상에 가깝게 만나 합성 진폭이 커졌습니다."
elif abs(delta_phi_wrapped - np.pi) < 0.25:
    kind, badge_cls = "상쇄 간섭", "badge-neg"
    interp = "직접파와 반사파가 반대 위상에 가깝게 만나 합성 진폭이 크게 줄었습니다."
else:
    kind, badge_cls = "부분 간섭", "badge-mid"
    interp = "보강과 상쇄 사이의 중간 간섭 상태입니다."

# 1. 파동 전달 경로 (SVG)
st.markdown('<div class="section-title">〰️ 파동 전달 경로</div>', unsafe_allow_html=True)
st.markdown(
    f"""
    <svg viewBox="0 0 960 230" width="100%" style="border-radius:14px;border:1px solid rgba(125,211,252,0.24);background:linear-gradient(180deg,#0b4f6c 0%,#062c43 60%,#16222b 100%);">
        <line x1="0" y1="24" x2="960" y2="24" stroke="#7dd3fc" stroke-opacity="0.45" stroke-width="2"/>
        <text x="16" y="17" fill="#bae6fd" font-size="12">Surface</text>
        <text x="855" y="218" fill="#cbd5e1" font-size="12">Depth: {depth} m</text>
        <circle cx="115" cy="96" r="14" fill="#38bdf8" fill-opacity="0.25" stroke="#7dd3fc" stroke-width="2"/>
        <circle cx="115" cy="96" r="6" fill="#e0f2fe"/>
        <text x="72" y="132" fill="#e0f2fe" font-size="13" font-weight="bold">Source ({species})</text>
        <circle cx="845" cy="96" r="9" fill="#f8fafc"/>
        <text x="808" y="126" fill="#e0f2fe" font-size="13" font-weight="bold">Receiver</text>
        <line x1="129" y1="96" x2="836" y2="96" stroke="#f8fafc" stroke-width="2.5"/>
        <rect x="442" y="64" width="84" height="22" rx="6" fill="#0f172a" stroke="#7dd3fc"/>
        <text x="462" y="79" fill="#e0f2fe" font-size="12">Direct</text>
        <polyline points="127,104 480,176 838,104" fill="none" stroke="#fbbf24" stroke-width="2.1" stroke-dasharray="7,6"/>
        <rect x="405" y="186" width="154" height="22" rx="6" fill="#0f172a" stroke="#fbbf24"/>
        <text x="418" y="201" fill="#fde68a" font-size="12">Reflected (Δr={delta_r:.1f} m)</text>
    </svg>
    """,
    unsafe_allow_html=True,
)

# 2. 파형 그래프
st.markdown('<div class="section-title">📊 파형 그래프 (Direct / Reflected / Sum)</div>', unsafe_allow_html=True)
plt.rcParams["figure.facecolor"] = "#081d36"
plt.rcParams["axes.facecolor"] = "#07192e"

x = np.linspace(0, 2.0, 600)
k = 2.0 * np.pi / wavelength
y_dir = a_dir * np.sin(k * x)
y_ref = a_ref * np.sin(k * x - (2.0 * np.pi * delta_r / wavelength) - phi_refl)
y_sum = y_dir + y_ref

fig, ax = plt.subplots(figsize=(10.5, 3.2))
ax.plot(x, y_dir, color="#38bdf8", linewidth=1.9, label="Direct")
ax.plot(x, y_ref, color="#fb923c", linestyle="--", linewidth=1.9, label="Reflected")
ax.plot(x, y_sum, color="#4ade80", linestyle="-.", linewidth=2.3, label="Sum")
ax.set_xlabel("Distance x (m)", color="#cbd5e1")
ax.set_ylabel("Amplitude", color="#cbd5e1")
ax.tick_params(colors="#cbd5e1")
ax.grid(True, color="#1e3a5f", alpha=0.5)
for spine in ax.spines.values():
    spine.set_color("#334155")
ax.legend(facecolor="#0b294a", edgecolor="#38bdf8", labelcolor="#e2e8f0", loc="upper right")
st.pyplot(fig, use_container_width=True)

# 3. 핵심 지표 + 에너지 분포
st.markdown('<div class="section-title">⚡ 간섭 결과 및 에너지 분포</div>', unsafe_allow_html=True)
left_col, right_col = st.columns([1.35, 1.0])

with left_col:
    m1, m2, m3, m4 = st.columns(4)
    metrics = [
        ("합성 진폭", f"{amp_total:.2f}"),
        ("파장 λ", f"{wavelength:.2f} m"),
        ("Δr / λ", f"{ratio:.2f}"),
        ("위상차 Δφ", f"{delta_phi_wrapped:.2f} rad"),
    ]
    for col, (lbl, val) in zip([m1, m2, m3, m4], metrics):
        col.markdown(
            f'<div class="kpi-card"><div class="kpi-label">{lbl}</div><div class="kpi-value">{val}</div></div>',
            unsafe_allow_html=True,
        )

    st.markdown("<div style='height:10px;'></div>", unsafe_allow_html=True)
    st.markdown(
        f"""
        <div class="note-box">
            간섭 유형: <span class="badge {badge_cls}">{kind}</span>
            &nbsp;·&nbsp; 상대 에너지 비율: <b>{energy_ratio*100:.1f}%</b><br>
            <span style="display:inline-block;margin-top:6px;">{interp}</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

with right_col:
    grid_r = np.linspace(0.0, float(delta_r_max), 300)
    phi_grid = (2.0 * np.pi * grid_r / wavelength) + phi_refl
    amp_grid = np.sqrt(a_dir**2 + a_ref**2 + 2.0 * a_dir * a_ref * np.cos(phi_grid))
    energy_grid = (amp_grid / max_possible) ** 2 if max_possible > 0 else np.zeros_like(amp_grid)

    fig2, ax2 = plt.subplots(figsize=(5.5, 2.25))
    im = ax2.imshow(
        energy_grid[np.newaxis, :],
        aspect="auto",
        cmap="turbo",
        vmin=0.0,
        vmax=1.0,
        extent=[0.0, float(delta_r_max), 0.0, 1.0],
    )
    ax2.axvline(delta_r, color="white", linestyle="--", linewidth=1.6)
    ax2.set_yticks([])
    ax2.set_xlabel("Delta r (m)", color="#cbd5e1")
    ax2.tick_params(colors="#cbd5e1")
    for spine in ax2.spines.values():
        spine.set_color("#334155")
    cbar = plt.colorbar(im, ax=ax2, fraction=0.045, pad=0.02)
    cbar.ax.tick_params(colors="#cbd5e1", labelsize=8)
    st.pyplot(fig2, use_container_width=True)
