"""사칙연산 계산기 (실습용, 빈칸 채우기)

노트북(basic_python.ipynb)의 '3. 내가 만든 함수 불러오기'에서 사용합니다.
- 노트북에서:  import calculation  →  calculation.add(1, 2)
- 터미널에서:  python calculation.py

할 일: 아래 TODO 4곳을 채워서 곱하기(*)와 나누기(/)도 되게 만들어 보세요.
정답은 calculation_orig.py 에 있습니다.
"""


def add(x, y):
    return x + y


def sub(x, y):
    return x - y


# TODO 1. 곱하기 함수(mul)를 만들어 보세요.
# def mul( , ):
#     return


# TODO 2. 나누기 함수(div)를 만들어 보세요.


def main():
    num1 = float(input('Enter your first number: '))
    num2 = float(input('Enter your second number: '))
    type_ = input('Enter type of operation (+, -, *, or /): ')

    if type_ == '+':
        print(add(num1, num2))
    elif type_ == '-':
        print(sub(num1, num2))

    # TODO 3. type_가 '*'라면 mul 함수의 결과를 출력하세요.
    # elif type_ == :
    #     print()

    # TODO 4. type_가 '/'라면 div 함수의 결과를 출력하세요.

    else:
        print("Invalid type of operation: '{}'".format(type_))


# 터미널에서 직접 실행할 때만 main()이 돌아갑니다. (import 할 때는 실행되지 않음)
if __name__ == '__main__':
    main()
