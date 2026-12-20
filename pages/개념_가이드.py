import streamlit as st

st.set_page_config(page_title="개념 가이드 · PIXEL FISH WAVE SIM", page_icon="📘", layout="wide")

st.markdown(
    """
    <style>
        .guide-card {
            background: #f7fdff;
            color: #0b2239;
            border: 3px solid #0b2239;
            box-shadow: 5px 5px 0px #0b2239;
            padding: 16px 18px;
            margin-bottom: 14px;
        }
        @media (prefers-color-scheme: dark) {
            .guide-card {
                background: #102a43;
                color: #f0f9ff;
                border-color: #7dd3fc;
                box-shadow: 5px 5px 0px #020b14;
            }
        }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown('<div class="guide-card"><h2>📘 처음 보는 사람을 위한 수중 음파 간섭 가이드</h2><p>물고기가 낸 소리가 센서까지 가는 길에 부딪히며 커졌다 작아지는 원리를 쉽게 풀어 쓴 페이지예요.</p></div>', unsafe_allow_html=True)

col1, col2 = st.columns(2)
with col1:
    st.markdown(
        """
        <div class="guide-card">
            <h3>1. 왜 소리가 두 갈래로 올까?</h3>
            <p>물속에서 물고기가 소리를 내면 센서에 <b>직접 닿는 소리(직접파)</b>와 바닥·경계를 맞고 튕겨 오는 <b>반사파</b>가 함께 생겨요. 두 파동이 겹치는 현상이 <b>간섭</b>이에요.</p>
            <ul>
                <li><b>보강 간섭:</b> 산과 산이 만나 소리가 커짐</li>
                <li><b>상쇄 간섭:</b> 산과 골이 만나 소리가 작아짐</li>
                <li><b>에너지 비례:</b> 진폭이 2배면 에너지는 약 4배 (E ∝ A²)</li>
            </ul>
        </div>
        """,
        unsafe_allow_html=True,
    )
with col2:
    st.markdown(
        """
        <div class="guide-card">
            <h3>2. 이 시뮬레이터 읽는 법</h3>
            <ol>
                <li><b>어종 프리셋:</b> 대구(0.1~0.5 kHz), 성대(0.1~0.8 kHz) 참고 대역을 골라요.</li>
                <li><b>경로 차이 Δr:</b> 직접파와 반사파의 거리 차이를 바꿔 봐요.</li>
                <li><b>반사 위상·감쇠:</b> 튕길 때 위상이 뒤집히는지(π rad), 얼마나 약해지는지 조절해요.</li>
                <li><b>그래프 확인:</b> 초록 점선(Sum)이 커지면 보강, 납작해지면 상쇄예요.</li>
            </ol>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown(
    """
    <div class="guide-card">
        <h3>3. 꼭 알아둘 과학적 한계</h3>
        <p>이 앱은 고등 물리 탐구용 <b>단일 사인파 시뮬레이터</b>예요. 실제 바다의 온도·염분 변화, 다중 반사, 펄스·군집 발성음 전체를 그대로 복원하지는 않으며, <b>참조기</b>는 원문 수치 확인 후 추후 추가할 예정이에요.</p>
    </div>
    """,
    unsafe_allow_html=True,
)
