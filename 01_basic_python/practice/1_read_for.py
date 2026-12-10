# [파일 읽기 2] for 문으로 한 줄씩 읽기
# 각 줄 끝의 줄바꿈(\n)과 print의 줄바꿈이 겹쳐 빈 줄이 함께 보입니다.
# (빈 줄을 없애려면 print(line.strip()) 으로 바꿔 보세요.)
# 실행: practice 폴더에서  python 1_read_for.py
f = open('test.txt', 'r', encoding='utf-8')
for line in f:
    print(line)
f.close()
