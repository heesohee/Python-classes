# [파일 읽기 1] read(): 파일 전체를 문자열 하나로 읽기
# read.py 와 같은 내용이며, 읽자마자 출력하는 순서만 다릅니다.
# 실행: practice 폴더에서  python 1_read.py
f = open('test.txt', 'r', encoding='utf-8')
data = f.read()
print(data)
f.close()
