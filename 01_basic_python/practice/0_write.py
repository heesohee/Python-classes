# [파일 쓰기 0] 빈 파일 만들기
# 'w' 모드로 열면 파일이 없을 때 새로 만들고, 있으면 내용을 지웁니다.
# 실행: practice 폴더에서  python 0_write.py   → new_file.txt 생성
f = open('new_file.txt', 'w', encoding='utf-8')
f.close()
