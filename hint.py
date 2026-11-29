"힌트 관리 모듈 (게임당 최대 3회, 중복 힌트 방지)."

import random


class HintManager:
    def __init__(self, answer: list[int], max_hints: int = 3):
        self.answer = answer
        self.max_hints = max_hints
        self.remaining = max_hints
        self.revealed: list[int] = []

    def get_hint(self) -> tuple[bool, str]:
        """
        남은 힌트가 있으면 아직 공개되지 않은 정답 숫자 1개를 반환합니다.
        반환: (성공 여부, 메시지)
        """
        raise NotImplementedError