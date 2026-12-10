# [명령행 인자 1] argparse 로 읽을 파일 이름을 실행할 때 받기
# 실행: practice 폴더에서  python rosalind_dna.py rosalind_dna.txt
# 도움말:                 python rosalind_dna.py -h
import argparse

parser = argparse.ArgumentParser(description='텍스트 파일을 읽어 내용을 출력합니다.')
parser.add_argument('input_file', type=str, help='읽을 파일 경로')
args = parser.parse_args()

with open(args.input_file, 'r', encoding='utf-8') as infile:
    content = infile.read()

print(content)
