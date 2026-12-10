# [파일 읽기 1] read(): 파일 전체를 문자열 하나로 읽기
# 실행: practice 폴더에서  python read.py
f = open('test.txt', 'r', encoding='utf-8')
content = f.read()
f.close()
print(content)
