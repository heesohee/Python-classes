# 03. ChatGPT를 활용한 데이터 분석

ChatGPT에게 분석을 맡겨 보고, 그 결과가 맞는지 **직접 pandas 코드로 검증**하는 실습입니다.
한국인유전체역학조사(KoGES) 일반인 코호트 기반조사 자료로 EDA(탐색적 데이터 분석)를 합니다.

> **데이터는 이 저장소에 없습니다.** KoGES 자료는 질병관리청 국립보건연구원에 분양을 신청해 승인받은 사람만 쓸 수 있습니다.
> 받은 파일(`BASE_DATA1~3.csv`, 코드북 xlsx)을 `전달/` 폴더에 넣으면 노트북이 그대로 동작합니다.
> 이 파일들과 분석 결과 csv(`data/`)는 `.gitignore`로 막아 두어 실수로 올라가지 않습니다.

## 진행 순서

1. **슬라이드** 순서대로 봅니다.
   - `chatGPT-part1-1.pptx` → `chatGPT-part1-2.pptx` → `chatGPT-part2.pptx`
2. **원본 데이터 살펴보기** `전달/` 폴더 (분양받은 파일을 넣어 둔 곳)
   - `BASE_DATA1.csv`: 대상자 기본 정보 (성별, 나이, 소득, 결혼 등)
   - `BASE_DATA2.csv`: 병력·가족력(고혈압, 당뇨 등)과 음주 등 생활습관
   - `BASE_DATA3.csv`: 신체 계측(혈압, 키, 몸무게, BMI)과 혈액 검사
   - 변수 뜻은 `KoGES ... 코드북(ver3.9)_202401.xlsx`에서 찾습니다.
3. **ChatGPT에게 분석 시키기** 슬라이드의 프롬프트로 ChatGPT에 데이터를 올려 병합·전처리·BMI 분류를 시킵니다.
   결과 csv는 `data/`에 저장해 두고 비교에 씁니다.
4. **직접 검증하기** `부트캠프_EDA.ipynb`를 실행하며 같은 과정을 코드로 해 보고 ChatGPT 결과와 비교합니다.
   - 데이터 로드 → 정제 → 병합·변수 선정·이상치·결측치 처리 → 단변량/다변량 EDA

## 실행 방법

```bash
pip install -r ../requirements.txt   # missingno 포함
cd 03_chatGPT
jupyter notebook 부트캠프_EDA.ipynb
```
노트북은 `./전달/BASE_DATA1.csv` 경로로 데이터를 읽으므로 반드시 `03_chatGPT` 폴더에서 엽니다.

## data/ 폴더 (ChatGPT 분석 결과, 저장소에는 없음)

| 파일 | 내용 |
|---|---|
| `1_merged_data.csv` | 세 데이터를 병합한 결과 |
| `2_analysis_table_full.csv` | 분석용 변수를 정리한 표 |
| `3_analysis_table_with_bmi_category.csv` | BMI 범주를 추가한 표 |
| `4o_1_*` ~ `4o_4_*` | 같은 과정을 GPT-4o로 다시 한 결과 (병합 → 전처리 → 필터 → BMI 범주) |

## 기타

- `전달/koreanize_matplotlib-0.1.1-py3-none-any.whl`: 인터넷이 안 될 때 쓰는 한글 폰트 패키지 설치 파일입니다.
  인터넷이 되면 `pip install koreanize-matplotlib`로 충분합니다.

## 파일 한눈에 보기

```
03_chatGPT/
├── chatGPT-part1-1.pptx, chatGPT-part1-2.pptx, chatGPT-part2.pptx   강의 슬라이드
├── 부트캠프_EDA.ipynb          검증용 EDA 노트북 (출력 지운 상태)
├── 전달/                       분양받은 원본 데이터 + 코드북을 넣는 곳 (저장소에는 whl만 있음)
└── data/                       ChatGPT 분석 결과 (저장소에는 없음)
```
