# [명령행 인자 2] Rosalind 'Counting DNA Nucleotides' 문제
# DNA 서열에서 A, C, G, T 가 각각 몇 개인지 셉니다.
# 출처: https://rosalind.info/problems/dna/
#
# 실행:  python rosalind_dna_test.py --seq ATAGATCACGTAGT
# 결과:  5 2 3 4
#
# 도전: rosalind_dna.txt 의 서열로도 세어 보세요.
#       python rosalind_dna_test.py --seq $(cat rosalind_dna.txt)
import argparse

parser = argparse.ArgumentParser(description='DNA 서열의 A, C, G, T 개수를 셉니다.')
parser.add_argument('--seq', required=True, help='DNA 서열 (예: ATAGATCACGTAGT)')
args = parser.parse_args()
sequence = args.seq

A = 0
C = 0
G = 0
T = 0

for base in sequence:
    if base == 'A':
        A += 1
    elif base == 'C':
        C += 1
    elif base == 'G':
        G += 1
    elif base == 'T':
        T += 1

print(A, C, G, T)
