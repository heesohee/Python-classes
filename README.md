# Python Classes for Data Science

데이터 사이언스를 위한 Python 교육 과정 자료입니다. 기초 Python부터 고급 데이터 분석까지 단계별 학습을 제공합니다.

## 📚 교육 과정 구성

### 📁 [01_basic_python/](./01_basic_python/)
**Python 기초 문법 및 프로그래밍**
- 기본 문법, 데이터 타입, 제어문
- 파일 입출력 및 문자열 처리
- 생물정보학 기초 문제 (Rosalind 문제 포함)
- 실습 파일 및 정답 제공

**주요 파일:**
- `basic_python.ipynb`: 기초 문법 실습
- `practice/`: 다양한 연습 문제
- `answer/`: 실습 정답

### 📁 [02_pandas_analysis/](./02_pandas_analysis/)
**Pandas를 활용한 데이터 분석**
- 데이터 로딩, 탐색, 변환
- 데이터 추출 및 필터링
- 요약 통계 및 그룹화
- 데이터 전처리 및 정제

**주요 파일:**
- `01_Basic.ipynb`: Pandas 기초
- `02_Extract.ipynb`: 데이터 추출
- `03_Summary.ipynb`: 요약 통계
- `04_Handling.ipynb`: 데이터 처리
- `data/`: 실습용 데이터셋
- `answer/`: 실습 정답

### 📁 [03_chatGPT/](./03_chatGPT/)
**ChatGPT를 활용한 데이터 분석**
- AI 도구를 활용한 효율적 분석
- 실제 데이터셋(KoGES) 분석 실습
- EDA(탐색적 데이터 분석) 자동화
- 코드 생성 및 최적화

**주요 파일:**
- `부트캠프_EDA.ipynb`: 실제 데이터 EDA 실습
- `data/`: KoGES 데이터 및 분석 결과
- `전달/`: 교육 자료 및 데이터

### 📁 [04_statistics/](./04_statistics/)
**통계 분석 및 생물정보학 응용**
- 기초 통계 개념 및 검정
- 유전자 발현 데이터 분석
- 가설 검정 및 p-value 해석
- 생물학적 데이터 통계 처리

**주요 파일:**
- `practice-1-2_basic.ipynb`: 기초 통계 실습
- `practice-1-2_gene.ipynb`: 유전자 데이터 분석
- `data/`: 통계 분석용 데이터

## 🎯 학습 목표

### 초급 (01_basic_python)
- Python 기본 문법 숙달
- 파일 처리 및 문자열 조작
- 기초 알고리즘 구현

### 중급 (02_pandas_analysis)
- 데이터 분석 라이브러리 활용
- 실제 데이터셋 처리 경험
- 데이터 시각화 기초

### 고급 (03_chatGPT, 04_statistics)
- AI 도구 활용 데이터 분석
- 통계적 추론 및 검정
- 생물정보학 데이터 분석

## 🛠️ 필요 패키지

```python
# 기본 패키지
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# 통계 분석
import scipy.stats as stats
from scipy import stats

# 시각화
import plotly.express as px
import plotly.graph_objects as go

# 한글 폰트 (선택사항)
from koreanize_matplotlib import *
```

## 📖 사용 방법

### 1. 순차적 학습
```bash
# 1단계: Python 기초
cd 01_basic_python/
jupyter notebook basic_python.ipynb

# 2단계: 데이터 분석
cd ../02_pandas_analysis/
jupyter notebook 01_Basic.ipynb

# 3단계: 고급 분석
cd ../03_chatGPT/
jupyter notebook 부트캠프_EDA.ipynb
```

### 2. 특정 주제 학습
- 통계 분석만: `04_statistics/`
- 데이터 처리만: `02_pandas_analysis/`
- AI 활용: `03_chatGPT/`

## 📊 실습 데이터

### 포함된 데이터셋
- **Gapminder**: 국가별 경제/인구 데이터
- **Billboard**: 음악 차트 데이터
- **KoGES**: 한국인 유전체 역학조사 데이터
- **Cancer Transcriptome**: 암 전사체 데이터
- **Survey Data**: 설문조사 데이터

## 🎓 교육 자료

각 디렉토리에는 PowerPoint 강의 자료가 포함되어 있습니다:
- `basic_python_v1.0.pptx`
- `pandas_analysis_v1.0.pptx`
- `chatGPT-part1-1.pptx`, `chatGPT-part1-2.pptx`, `chatGPT-part2.pptx`
- `statistics_v1.0.pptx`

## 💡 특징

- **실습 중심**: 이론보다 실제 코딩 경험 강조
- **정답 제공**: 모든 실습에 대한 해답 포함
- **실제 데이터**: 생물정보학 및 실제 연구 데이터 활용
- **AI 도구 활용**: 최신 AI 도구를 활용한 효율적 분석 방법 제시

## 📝 라이선스

이 프로젝트는 MIT 라이선스 하에 배포됩니다. 자세한 내용은 [LICENSE](./LICENSE) 파일을 참조하세요.
