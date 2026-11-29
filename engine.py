"숫자야구  엔진 모듈 (정답 생성, 입력 검증, 판정)."

import random


def generate_answer() -> list[int]:
    """1~9 중 중복 없는 3자리 정답 리스트를 생성해 반환합니다."""
    raise NotImplementedError


def validate_guess(guess: str) -> tuple[bool, str]:
    """
    입력 문자열이 유효한지 검사합니다.
    반환: (유효 여부, 안내 메시지)
    """
    raise NotImplementedError


def score_guess(answer: list[int], guess: list[int]) -> tuple[int, int]:
    """
    정답과 추측을 비교해 (strikes, balls) 튜플을 반환합니다.
    """
    raise NotImplementedError