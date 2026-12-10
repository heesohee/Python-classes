# [파일 읽기 4] readline(): 한 번 부를 때마다 딱 한 줄만 읽기
# 실행: practice 폴더에서  python 3_read_readline.py   → 첫 줄만 출력
f = open('test.txt', 'r', encoding='utf-8')
line = f.readline()
print(line)
f.close()
