"""숫자야구 엔진 모듈 (정답 생성, 입력 검증, 판정)."""

import random


def generate_answer() -> list[int]:
    """1~9 중 중복 없는 3자리 정답 리스트를 생성해 반환합니다."""
    return random.sample(range(1, 10), 3)


def validate_guess(user_input: str) -> tuple[bool, str]:
    """
    입력 문자열이 유효한지 검사합니다.
    반환: (유효 여부, 안내 메시지)
    """
    if len(user_input) != 3 or not user_input.isdigit():
        return False, "1~9 사이의 서로 다른 숫자 3자리를 입력하세요."

    if "0" in user_input:
        return False, "0은 사용할 수 없습니다. 1~9 사이의 숫자를 입력하세요."

    if len(set(user_input)) != 3:
        return False, "중복되지 않는 숫자 3자리를 입력하세요."

    return True, ""


def score_guess(answer: list[int], guess: list[int]) -> tuple[int, int]:
    """정답과 추측을 비교해 (strikes, balls) 튜플을 반환합니다."""
    strikes = sum(1 for a, g in zip(answer, guess) if a == g)
    balls = sum(1 for g in guess if g in answer) - strikes
    return strikes, balls