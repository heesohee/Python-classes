# [파일 쓰기 1] 여러 줄 쓰기
# 1~10까지 한 줄씩 new_file.txt 에 씁니다. (기존 내용은 지워짐)
# 실행: practice 폴더에서  python write.py
filename = 'new_file.txt'

f = open(filename, 'w', encoding='utf-8')
for i in range(1, 11):
    data = f'{i} lines'
    f.write(data + '\n')

f.close()
