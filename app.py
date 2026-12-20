import numpy as np
import matplotlib.pyplot as plt
import streamlit as st

st.set_page_config(
    page_title="PIXEL FISH WAVE SIM",
    page_icon="🐟",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Press+Start+2P&display=swap');

        :root {
            --px-bg-top: #cfefff;
            --px-bg-mid: #7fd1f5;
            --px-bg-bot: #2b7a9b;
            --px-card: #f7fdff;
            --px-card-alt: #e3f5fc;
            --px-ink: #0b2239;
            --px-muted: #295270;
            --px-border: #0b2239;
            --px-accent: #0088cc;
            --px-shadow: #0b2239;
        }

        @media (prefers-color-scheme: dark) {
            :root {
                --px-bg-top: #0b2545;
                --px-bg-mid: #0a355c;
                --px-bg-bot: #051629;
                --px-card: #102a43;
                --px-card-alt: #163756;
                --px-ink: #f0f9ff;
                --px-muted: #bae6fd;
                --px-border: #7dd3fc;
                --px-accent: #38bdf8;
                --px-shadow: #020b14;
            }
        }

        .stApp {
            background: linear-gradient(180deg, var(--px-bg-top) 0%, var(--px-bg-mid) 52%, var(--px-bg-bot) 100%);
            color: var(--px-ink) !important;
            font-family: 'DungGeunMo', 'Pretendard', 'Apple SD Gothic Neo', monospace;
        }

        .stApp p, .stApp span, .stApp label, .stApp div, .stApp li, .stApp small {
            color: inherit;
        }

        [data-testid="stSidebar"] {
            background: var(--px-card-alt) !important;
            border-right: 3px solid var(--px-border) !important;
        }

        [data-testid="stSidebar"] * {
            color: var(--px-ink) !important;
        }

        .px-card {
            background: var(--px-card);
            color: var(--px-ink);
            border: 3px solid var(--px-border);
            border-radius: 0px;
            box-shadow: 5px 5px 0px var(--px-shadow);
            padding: 14px 16px;
            margin-bottom: 12px;
        }

        .px-title {
            font-family: 'Press Start 2P', 'DungGeunMo', monospace;
            font-size: 18px;
            line-height: 1.5;
            color: var(--px-ink);
        }

        .px-sub {
            color: var(--px-muted);
            font-size: 13px;
            margin-top: 6px;
        }

        .px-heading {
            font-size: 16px;
            font-weight: 800;
            color: var(--px-ink);
            border-bottom: 2px dashed var(--px-border);
            padding-bottom: 6px;
            margin: 14px 0 10px 0;
        }

        .px-kpi-lbl {
            font-size: 11px;
            color: var(--px-muted);
            font-weight: 700;
        }

        .px-kpi-val {
            font-family: 'Press Start 2P', monospace;
            font-size: 15px;
            color: var(--px-accent);
            margin-top: 6px;
        }

        .px-badge {
            display: inline-block;
            padding: 4px 10px;
            border: 2px solid var(--px-border);
            font-weight: 800;
            font-size: 12px;
            background: #fef08a;
            color: #0b2239 !important;
        }

        .px-badge-pos {
            background: #86efac;
            color: #052e16 !important;
        }

        .px-badge-neg {
            background: #fca5a5;
            color: #450a0a !important;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# 상단 헤더
h1, h2 = st.columns([4.3, 1.3])
with h1:
    st.markdown(
        """
        <div class="px-card">
            <div class="px-title">🐟 PIXEL FISH WAVE SIM</div>
            <div class="px-sub">
                대구·성대 참고 대역 기반 픽셀 수중 음파 간섭 시뮬레이터 · 교육용 단일 사인파 모델
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
with h2:
    st.link_button(
        "GITHUB",
        "https://github.com/kimhye5799-droid/marine-fish-wave-simulator",
        use_container_width=True,
    )
    with st.popover("INFO / 한계", use_container_width=True):
        st.write("대구: 0.1~0.5 kHz (참고용)")
        st.write("성대: 0.1~0.8 kHz (참고용)")
        st.write("참조기: 원문 수치 확인 후 보류")
        st.write("실제 어류 발성음 전체를 재현하지 않습니다.")

# 사이드바 설정
with st.sidebar:
    st.markdown("### 🕹️ PIXEL CONTROLS")
    species = st.selectbox("어종 프리셋", ["대구", "성대", "사용자 직접 입력"])
    presets = {
        "대구": (100, 500, 300, "0.1~0.5 kHz (참고용)"),
        "성대": (100, 800, 400, "0.1~0.8 kHz (참고용)"),
        "사용자 직접 입력": (20, 2000, 500, "가상 실험용 주파수"),
    }
    f_min, f_max, f_default, band_desc = presets[species]
    st.caption(f"대역: {band_desc}")

    freq = st.slider("주파수 f (Hz)", f_min, f_max, f_default, step=10)
    amp_in = st.slider("진폭 A", 0.2, 2.0, 1.0, step=0.1)
    delta_r_max = st.selectbox("경로차 범위 (m)", [15.0, 30.0, 50.0], index=1)
    delta_r = st.slider("경로 차이 Δr (m)", 0.0, float(delta_r_max), min(5.0, float(delta_r_max)), step=0.1)
    depth = st.slider("수심 (m)", 10, 300, 100, step=10)
    v = st.number_input("수중 음속 v (m/s)", 1400.0, 1600.0, 1500.0, step=10.0)
    boundary = st.selectbox("반사 위상", ["동위상/경계 가정 (0 rad)", "위상 반전 (π rad)"])
    refl_decay = st.slider("반사파 감쇠", 0.3, 1.0, 1.0, step=0.05)

# 물리 계산
phi_refl = np.pi if boundary.startswith("위상 반전") else 0.0
wavelength = v / freq
ratio = delta_r / wavelength
delta_phi = (2.0 * np.pi * delta_r / wavelength) + phi_refl
delta_phi_wrapped = float(delta_phi % (2.0 * np.pi))

a_dir = amp_in
a_ref = amp_in * refl_decay
amp_total = float(np.sqrt(a_dir**2 + a_ref**2 + 2.0 * a_dir * a_ref * np.cos(delta_phi)))
max_possible = a_dir + a_ref
energy_ratio = (amp_total / max_possible) ** 2 if max_possible > 0 else 0.0

dist_peak = min(delta_phi_wrapped, 2.0 * np.pi - delta_phi_wrapped)
if dist_peak < 0.25:
    kind, badge_cls = "보강 간섭", "px-badge-pos"
    msg = "물고기 소리 파형이 같은 위상으로 만나 크게 증폭됐어요!"
elif abs(delta_phi_wrapped - np.pi) < 0.25:
    kind, badge_cls = "상쇄 간섭", "px-badge-neg"
    msg = "직접파와 반사파가 반대 위상으로 만나 소리가 약해졌어요!"
else:
    kind, badge_cls = "부분 간섭", ""
    msg = "보강과 상쇄 사이의 중간 간섭 상태예요."

fish_color = "#ff9f43" if species == "대구" else ("#ff6b81" if species == "성대" else "#feca57")

# 픽셀 물고기 SVG 경로 맵
st.markdown('<div class="px-heading">👾 PIXEL SONAR PATH</div>', unsafe_allow_html=True)
st.markdown(
    f"""
    <div class="px-card" style="padding:8px;">
        <svg viewBox="0 0 960 220" width="100%" shape-rendering="crispEdges"
             style="background:linear-gradient(180deg,#56ccf2 0%,#1d70b8 65%,#143642 100%);border:2px solid #0b2239;">
            <!-- 픽셀 수면 -->
            <rect x="0" y="0" width="960" height="18" fill="#e0f7ff"/>
            <rect x="0" y="18" width="960" height="6" fill="#00a8e8"/>
            <text x="16" y="14" fill="#0b2239" font-size="11" font-weight="bold">SURFACE (0m)</text>
            <!-- 픽셀 해저 -->
            <rect x="0" y="196" width="960" height="24" fill="#c29b61"/>
            <rect x="40" y="190" width="24" height="6" fill="#4ecdc4"/>
            <rect x="260" y="188" width="18" height="8" fill="#4ecdc4"/>
            <rect x="700" y="188" width="22" height="8" fill="#4ecdc4"/>
            <text x="835" y="212" fill="#0b2239" font-size="11" font-weight="bold">DEPTH {depth}m</text>

            <!-- 픽셀 물고기 (Source) -->
            <rect x="72" y="88" width="12" height="24" fill="{fish_color}"/>
            <rect x="84" y="80" width="36" height="40" fill="{fish_color}"/>
            <rect x="120" y="88" width="12" height="24" fill="{fish_color}"/>
            <rect x="116" y="90" width="6" height="6" fill="#0b2239"/>
            <text x="64" y="140" fill="#ffffff" font-size="12" font-weight="bold">{species} FISH</text>

            <!-- 픽셀 음파 링 -->
            <rect x="144" y="76" width="6" height="48" fill="#ffffff" opacity="0.65"/>
            <rect x="160" y="64" width="6" height="72" fill="#ffffff" opacity="0.4"/>

            <!-- 수신기 픽셀 부표 -->
            <rect x="844" y="84" width="24" height="32" fill="#ffe66d" stroke="#0b2239" stroke-width="3"/>
            <text x="824" y="138" fill="#ffffff" font-size="12" font-weight="bold">SENSOR</text>

            <!-- 직접파 -->
            <line x1="136" y1="100" x2="840" y2="100" stroke="#ffffff" stroke-width="4"/>
            <rect x="444" y="74" width="84" height="20" fill="#0b2239"/>
            <text x="456" y="88" fill="#ffffff" font-size="11">DIRECT</text>

            <!-- 반사파 -->
            <polyline points="136,108 480,192 840,108" fill="none" stroke="#ffe66d" stroke-width="3" stroke-dasharray="10,8"/>
            <rect x="404" y="154" width="164" height="22" fill="#0b2239"/>
            <text x="414" y="169" fill="#ffe66d" font-size="11">REFLECT Δr={delta_r:.1f}m</text>
        </svg>
    </div>
    """,
    unsafe_allow_html=True,
)

# 지표 카드
c1, c2, c3, c4 = st.columns(4)
for col, lbl, val in zip(
    [c1, c2, c3, c4],
    ["SUM AMP", "WAVELENGTH λ", "Δr / λ", "PHASE Δφ"],
    [f"{amp_total:.2f}", f"{wavelength:.2f}m", f"{ratio:.2f}", f"{delta_phi_wrapped:.2f}r"],
):
    col.markdown(
        f'<div class="px-card"><div class="px-kpi-lbl">{lbl}</div><div class="px-kpi-val">{val}</div></div>',
        unsafe_allow_html=True,
    )

# 파형 + 에너지 분포
g1, g2 = st.columns([1.45, 1.0])
plt.rcParams["figure.facecolor"] = "#0f2942"
plt.rcParams["axes.facecolor"] = "#091929"

with g1:
    st.markdown('<div class="px-heading">📈 WAVE SUPERPOSITION</div>', unsafe_allow_html=True)
    x = np.linspace(0, 2.0, 600)
    k = 2.0 * np.pi / wavelength
    y_dir = a_dir * np.sin(k * x)
    y_ref = a_ref * np.sin(k * x - (2.0 * np.pi * delta_r / wavelength) - phi_refl)
    y_sum = y_dir + y_ref

    fig, ax = plt.subplots(figsize=(9, 3.1))
    ax.plot(x, y_dir, color="#38bdf8", linewidth=2, label="Direct")
    ax.plot(x, y_ref, color="#fbbf24", linestyle="--", linewidth=2, label="Reflected")
    ax.plot(x, y_sum, color="#4ade80", linestyle="-.", linewidth=2.4, label="Sum")
    ax.set_xlabel("Distance x (m)", color="#e2e8f0")
    ax.set_ylabel("Amp", color="#e2e8f0")
    ax.tick_params(colors="#e2e8f0")
    ax.grid(True, color="#1e3a5f", alpha=0.6)
    ax.legend(facecolor="#0f2942", edgecolor="#38bdf8", labelcolor="#f8fafc", loc="upper right")
    st.pyplot(fig, use_container_width=True)

with g2:
    st.markdown('<div class="px-heading">🟦 PIXEL ENERGY MAP</div>', unsafe_allow_html=True)
    grid_r = np.linspace(0.0, float(delta_r_max), 90)
    phi_grid = (2.0 * np.pi * grid_r / wavelength) + phi_refl
    amp_grid = np.sqrt(a_dir**2 + a_ref**2 + 2.0 * a_dir * a_ref * np.cos(phi_grid))
    energy_grid = (amp_grid / max_possible) ** 2 if max_possible > 0 else np.zeros_like(amp_grid)

    fig2, ax2 = plt.subplots(figsize=(5.5, 2.3))
    im = ax2.imshow(
        energy_grid[np.newaxis, :],
        aspect="auto",
        cmap="plasma",
        vmin=0.0,
        vmax=1.0,
        extent=[0.0, float(delta_r_max), 0.0, 1.0],
    )
    ax2.axvline(delta_r, color="#4ade80", linestyle="--", linewidth=2)
    ax2.set_yticks([])
    ax2.set_xlabel("Delta r (m)", color="#e2e8f0")
    ax2.tick_params(colors="#e2e8f0")
    cbar = plt.colorbar(im, ax=ax2, fraction=0.045, pad=0.02)
    cbar.ax.tick_params(colors="#e2e8f0", labelsize=8)
    st.pyplot(fig2, use_container_width=True)

st.markdown(
    f"""
    <div class="px-card">
        <span class="px-badge {badge_cls}">{kind}</span>
        &nbsp; <b>상대 에너지: {energy_ratio*100:.1f}%</b> · {msg}
    </div>
    """,
    unsafe_allow_html=True,
)
