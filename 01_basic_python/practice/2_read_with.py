# [파일 읽기 3] with 문: 블록이 끝나면 파일을 자동으로 닫아 줍니다 (close 불필요).
# 실행: practice 폴더에서  python 2_read_with.py
with open('rosalind_dna.txt', 'r', encoding='utf-8') as file:
    content = file.read()
    print(content)
