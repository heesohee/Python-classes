# Python Classes for Data Science

데이터 사이언스 입문자를 위한 Python 강의 자료입니다.
Python 기초 → pandas 데이터 분석 → ChatGPT로 EDA → 통계 순서로 진행합니다.

각 폴더 = 강의 하나. 폴더마다 **실습 노트북 + 데이터 + 정답**이 들어 있고,
폴더 안 `README.md`에 무엇을 어떤 순서로 하면 되는지 적어 두었습니다.

> 강의 슬라이드는 회사 저작권 자료라 이 저장소에 포함하지 않습니다. 노트북과 README만으로 따라올 수 있게 정리했습니다.

| 순서 | 폴더 | 내용 | 실습 환경 |
|:--:|---|---|---|
| 1 | [01_basic_python](./01_basic_python/) | 라이브러리 불러오기, 내가 만든 모듈, 파일 입출력, 명령행 인자 | Colab 또는 로컬 |
| 2 | [02_pandas_analysis](./02_pandas_analysis/) | DataFrame 기초, 추출, 요약·그룹화, 병합·결측치 | 로컬 Jupyter 또는 Colab |
| 3 | [03_chatGPT](./03_chatGPT/) | ChatGPT로 분석한 결과를 직접 코드로 검증하는 EDA (KoGES 자료) | 로컬 Jupyter |
| 4 | [04_statistics](./04_statistics/) | 기초 통계, t-검정, 유전자 발현 데이터 분석, PCA | Colab 또는 로컬 |

## 빠른 시작

### 방법 A. Google Colab (설치 없음)
1. 노트북(`.ipynb`)을 [Colab](https://colab.research.google.com/)에서 엽니다. (파일 → 노트북 업로드)
2. 노트북 맨 위 **▶ 시작하기 전에** 칸을 읽고, 필요한 데이터 파일을 함께 올립니다.

### 방법 B. 내 컴퓨터 (로컬 Jupyter)
```bash
git clone git@github.com:heesohee/Python-classes.git
cd Python-classes
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter notebook
```
**노트북은 그 노트북이 들어 있는 폴더에서 엽니다.** 데이터 경로가 모두 노트북 위치 기준(`./data/...`)이기 때문입니다.

## 폴더 공통 규칙

| 이름 | 뜻 |
|---|---|
| `*.ipynb` (폴더 바로 아래) | 실습 노트북 (빈칸을 채우며 진행) |
| `answer/` | 실습 노트북의 정답 |
| `data/` | 실습 데이터 |
| `practice/` | 터미널에서 실행하는 연습용 `.py` 파일 |

각 노트북 맨 위에는 **▶ 시작하기 전에** 칸이 있어서, 어떤 파일이 필요하고 어디서 실행해야 하는지 알려 줍니다.

## 실습 데이터

| 데이터 | 위치 | 설명 |
|---|---|---|
| Gapminder, Billboard, Pew, Survey 등 | `02_pandas_analysis/data/` | pandas 교재용 공개 데이터셋 |
| lapis_korea | `02_pandas_analysis/data/` | 국내 코로나19 바이러스 변이(lineage) 기록, DataFrame 기초 실습용 |
| KoGES 일반인 코호트 | `03_chatGPT/전달/` (직접 넣기) | 한국인유전체역학조사 기반조사 자료. 분양 자료라 저장소에는 없음 |
| 성적(score_donga) | `04_statistics/data/` | 기초 통계 실습용 |
| Cancer Transcriptome 50 genes | `04_statistics/data/` | 유전자 발현 비교·PCA 실습용 |

## 라이선스

MIT 라이선스. 자세한 내용은 [LICENSE](./LICENSE)를 보세요.
