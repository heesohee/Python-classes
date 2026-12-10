"""사칙연산 계산기 (정답)

calculation.py 의 빈칸을 모두 채운 버전입니다.
실행:  python calculation_orig.py
"""


def add(x, y):
    return x + y


def sub(x, y):
    return x - y


def mul(x, y):
    return x * y


def div(x, y):
    return x / y


def main():
    num1 = float(input('Enter your first number: '))
    num2 = float(input('Enter your second number: '))
    type_ = input('Enter type of operation (+, -, *, or /): ')

    if type_ == '+':
        print(add(num1, num2))
    elif type_ == '-':
        print(sub(num1, num2))
    elif type_ == '*':
        print(mul(num1, num2))
    elif type_ == '/':
        if num2 == 0:
            print('0으로 나눌 수 없습니다.')
        else:
            print(div(num1, num2))
    else:
        print("Invalid type of operation: '{}'".format(type_))


if __name__ == '__main__':
    main()
