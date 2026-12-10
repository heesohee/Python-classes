# 02. pandas 데이터 분석

pandas로 데이터를 불러오고, 원하는 부분을 꺼내고, 요약하고, 합치는 방법을 배웁니다.

## 진행 순서

슬라이드 `pandas_analysis_v1.0.pptx`와 함께 노트북을 번호 순서대로 진행합니다.
노트북의 빈칸을 채우고, 막히면 `answer/`의 같은 이름 노트북을 봅니다.

| 순서 | 실습 노트북 | 정답 | 내용 | 데이터 |
|:--:|---|---|---|---|
| 1 | `01_Basic.ipynb` | `answer/Answer_01_Basic.ipynb` | DataFrame 만들기, 저장(`to_csv`), 불러오기(`read_csv`), 열 접근 | `lapis_korea.csv` |
| 2 | `02_Extract.ipynb` | `answer/Answer_02_Extract.ipynb` | Series/DataFrame, `loc`·`iloc`로 행·열 추출, 삭제 | `gapminder.tsv`, `scientists.csv` |
| 3 | `03_Summary.ipynb` | `answer/Answer_03_Summary.ipynb` | 기초 통계, `groupby`, `pivot`·`melt`, 시각화 | `gapminder.tsv`, `scientists.csv`, `pew.csv` |
| 4 | `04_Handling.ipynb` | `answer/Answer_04_Handling.ipynb` | `concat`, `merge`, 결측치·중복값 처리 | `concat_*.csv`, `survey_*.csv`, `country_timeseries.csv`, `billboard.csv` |

## 실행 위치와 데이터 경로

- 실습 노트북은 **`02_pandas_analysis` 폴더에서** 엽니다 → 경로 `./data/파일명`
- 정답 노트북은 **`answer` 폴더에서** 열리므로 → 경로 `../data/파일명`
- Colab에서는 왼쪽 📁 파일 패널에 `data` 폴더를 만들고 필요한 파일을 올리면 같은 경로로 동작합니다.

`01_Basic.ipynb`를 실행하면 `set_file_name.csv`가 만들어집니다. 연습 결과물이라 git에는 올라가지 않습니다(`.gitignore`).

## 파일 한눈에 보기

```
02_pandas_analysis/
├── pandas_analysis_v1.0.pptx   강의 슬라이드
├── 01_Basic.ipynb ~ 04_Handling.ipynb   실습 노트북 (빈칸)
├── answer/                     정답 노트북
└── data/                       실습 데이터 (csv, tsv)
```
