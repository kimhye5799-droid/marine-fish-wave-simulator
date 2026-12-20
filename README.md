# marine-fish-wave-simulator

해양 어류 음향 대역을 참고한 수중 음파 직접파·반사파 간섭 시뮬레이터

고등학교 2학년 물리 탐구 보고서(1학기 파동 간섭, 2학기 역학·에너지 관점 연계)의 구현 결과물입니다. 직접파와 반사파의 중첩에 따른 보강·상쇄 간섭을 시각화하며, 실제 어류의 복잡한 발성음을 재현하는 생물음향 복원 모델이 아니라 **교육용 단일 사인파 시뮬레이터**로 설계했습니다.

## 참고 주파수 대역 (교육용 참조)

수중 음속 $v = 1500\text{ m/s}$를 가정하고, 파장 $\lambda = v / f$ 기준으로 참고 범위를 안내합니다. 논문에 보고된 **주요 음향 에너지 대역**과 시뮬레이터 계산에 쓰이는 **단일 주파수($f$)**는 구분해서 다룹니다.

| 구분 | 참고 대역 (주요 에너지) | 환산 파장 범위 ($\lambda = v/f$) | 시뮬레이터 적용 |
| :--- | :--- | :--- | :--- |
| **대구** (*Gadus macrocephalus*) | $0.1 \sim 0.5\text{ kHz}$ ($100 \sim 500\text{ Hz}$) | $3.0 \sim 15.0\text{ m}$ | 1차 프리셋(대역 안내 + 슬라이더 연동) |
| **성대** (*Chelidonichthys kumu*) | $0.1 \sim 0.8\text{ kHz}$ ($100 \sim 800\text{ Hz}$) | $1.875 \sim 15.0\text{ m}$ | 1차 프리셋(대역 안내 + 슬라이더 연동) |
| **참조기** (*Larimichthys polyactis*) | 원문 수치 확인 필요 | 추후 계산 | 보류(피크 주파수·3 dB 대역폭 확인 후 추가 예정) |
| **사용자 직접 입력** | 가상 실험용 임의 주파수 | 사용자 설정값 기준 | 간섭 원리 비교용 |

## 주요 기능

- **입력 화면:** 어종 프리셋(`대구`, `성대`, `사용자 직접 입력`), 단일 주파수($f$) 조절, 수중 음속($1500\text{ m/s}$), 경로차($\Delta r$), 반사 시 위상 변화(`0 rad` / `π rad`) 설정
- **계산 화면:** 파장($\lambda$), 경로차 대비 비율($\Delta r / \lambda$), 총 위상차($\Delta \phi$), 합성 진폭 및 보강·상쇄·부분 간섭 판별
- **그래프 화면:** 직접파·반사파·합성파 파형 그래프 및 경로차에 따른 합성 진폭 변화 그래프
- **결과 해석:** 현재 간섭 상태 요약, 파장·경로차 관계, 주파수 변경 시 주기 변화 안내

## 실행 방법

```bash
git clone [https://github.com/kimhye5799-droid/marine-fish-wave-simulator.git](https://github.com/kimhye5799-droid/marine-fish-wave-simulator.git)
cd marine-fish-wave-simulator
pip install -r requirements.txt
streamlit run app.py
