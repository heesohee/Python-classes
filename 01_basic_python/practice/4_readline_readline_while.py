# [파일 읽기 5] while + readline(): 더 읽을 줄이 없을 때까지 반복
# 파일 끝에서 readline()은 빈 문자열('')을 돌려주므로 그때 멈춥니다.
# 실행: practice 폴더에서  python 4_readline_readline_while.py
f = open('test.txt', 'r', encoding='utf-8')
while True:
    line = f.readline()
    if not line:
        break
    print(line)
f.close()
