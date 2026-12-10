# 04. 통계 분석

pandas로 몸을 푼 뒤, 성적 데이터와 유전자 발현 데이터로 기초 통계·검정·상관·PCA를 해 봅니다.

## 진행 순서

1. **슬라이드** `statistics_v1.0.pptx`로 개념을 봅니다.
2. **`practice-1-2_basic.ipynb`** 기초 통계
   - pandas 몸풀기: DataFrame 만들기, 파일 읽기, 선택, 결측치, 그룹화
   - 성적 데이터 분석: 1반·2반 점수 비교, 과목별 상관도
   - 데이터: `data/score_donga.csv`, `data/score_donga_nona_filled.csv` (결측치를 채운 버전)
3. **`practice-1-2_gene.ipynb`** 유전자 발현 데이터 분석
   - 샘플별 평균, Control vs Treat 비교, 유전자별 t-검정, 시각화, 상관도와 PCA
   - 데이터: `data/cancer_transcriptome_50genes.csv` (유전자 50개 × Control 5, Treat 5)

## 실행 방법

노트북은 **Colab 기준**이지만 로컬에서도 그대로 실행됩니다.

| | Colab | 로컬 Jupyter |
|---|---|---|
| 첫 셀 (한글 폰트) | 실행 후 [런타임] → [세션 다시 시작] | 자동으로 건너뜀 |
| 데이터 읽기 셀 | 파일 선택 창이 뜨면 `data/`의 해당 csv 업로드 | `data/`에서 바로 읽음 |
| 그래프 한글 | 나눔 폰트 사용 | 깨지면 `import koreanize_matplotlib` |

로컬에서는 `04_statistics` 폴더에서 노트북을 엽니다.

## 파일 한눈에 보기

```
04_statistics/
├── statistics_v1.0.pptx        강의 슬라이드
├── practice-1-2_basic.ipynb    기초 통계 실습
├── practice-1-2_gene.ipynb     유전자 발현 데이터 실습
└── data/                       실습 데이터
```
