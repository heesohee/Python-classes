"""오늘의 점심 메뉴 뽑기

모듈을 import 하면 파일 안의 코드가 한 번 실행된다는 것을 보여주는 예제입니다.
- 노트북에서:  import lunch_menu       → import 하는 순간 메뉴가 한 번 출력됨
               lunch_menu.lunch()      → 다시 뽑기
- 터미널에서:  python lunch_menu.py
"""
import random

LUNCH_MENU = ['짜장면', '초밥', '김치찌개', '김밥', '치킨', '돈까스']


def lunch():
    """메뉴 하나를 무작위로 골라 출력하고 돌려줍니다."""
    menu = random.choice(LUNCH_MENU)
    print("오늘 점심 메뉴는? ", menu)
    return menu


lunch()
