# 01. Python 기초

라이브러리를 불러오는 법, 내가 만든 `.py` 파일을 모듈로 쓰는 법, 파일 읽기·쓰기, 명령행 인자를 배웁니다.

## 진행 순서

1. **슬라이드** `basic_python_v1.0.pptx`를 보며 개념을 익힙니다.
2. **노트북** `basic_python.ipynb`의 빈칸을 채웁니다.
   - 외부 라이브러리(pandas, matplotlib, sklearn) → 내장 라이브러리(math, os) → 내장 함수 → 내가 만든 모듈
   - 마지막 부분에서 `calculation.py`, `lunch_menu.py`를 불러옵니다.
   - 정답: `answer/Answer_basic_python.ipynb`
3. **모듈 만들기** `calculation.py`의 `TODO` 4곳을 채워 곱하기·나누기를 완성합니다.
   ```bash
   python calculation.py        # 숫자 두 개와 연산자를 입력
   ```
   정답: `calculation_orig.py`
4. **파일 입출력·명령행 인자** `practice/` 폴더로 이동해 아래 순서대로 실행해 봅니다.

## practice/ 실행 순서

모두 `practice` 폴더 안에서 실행합니다. (`cd practice`)

| 순서 | 파일 | 배우는 것 | 실행 |
|:--:|---|---|---|
| 1 | `0_write.py` | `open(..., 'w')`로 빈 파일 만들기 | `python 0_write.py` |
| 2 | `write.py` | 여러 줄 쓰기 | `python write.py` |
| 3 | `1_read.py` (= `read.py`) | `read()`로 전체 읽기 | `python 1_read.py` |
| 4 | `1_read_for.py` | `for`로 한 줄씩 읽기 | `python 1_read_for.py` |
| 5 | `2_read_with.py` | `with` 문 (자동 close) | `python 2_read_with.py` |
| 6 | `3_read_readline.py` | `readline()`으로 한 줄 읽기 | `python 3_read_readline.py` |
| 7 | `4_readline_readline_while.py` | `while` + `readline()`으로 끝까지 읽기 | `python 4_readline_readline_while.py` |
| 8 | `rosalind_dna.py` | `argparse`로 파일 이름 받기 | `python rosalind_dna.py rosalind_dna.txt` |
| 9 | `rosalind_dna_test.py` | [Rosalind DNA](https://rosalind.info/problems/dna/) 문제: A·C·G·T 개수 세기 | `python rosalind_dna_test.py --seq ATAGATCACGTAGT` → `5 2 3 4` |

입력용 파일: `test.txt`, `rosalind_dna.txt` / 쓰기 결과 파일: `new_file.txt`

## 파일 한눈에 보기

```
01_basic_python/
├── basic_python_v1.0.pptx      강의 슬라이드
├── basic_python.ipynb          실습 노트북 (빈칸)
├── answer/
│   └── Answer_basic_python.ipynb   정답 노트북
├── calculation.py              계산기 모듈 (빈칸, TODO)
├── calculation_orig.py         계산기 모듈 (정답)
├── lunch_menu.py               import하면 실행되는 모듈 예제
└── practice/                   파일 입출력·argparse 연습
```

## Colab에서 할 때

노트북은 Colab 기준으로 만들어졌습니다. `calculation.py`, `lunch_menu.py`를
Google Drive의 `내 드라이브/Colab Notebooks/`에 올린 뒤 노트북을 위에서부터 실행하세요.
로컬 Jupyter에서는 `drive.mount`와 `os.chdir('/content/drive/...')` 셀을 건너뜁니다.
