class HintManager:
    def __init__(self, answer: list[int], max_hints: int = 3) -> None:
        self.answer = answer
        self.max_hints = max_hints
        self.hints_used = 0
        self._given_hints: set[str] = set()

    def get_hint(self) -> tuple[bool, str]:
        if self.hints_used >= self.max_hints:
            return False, f"힌트는 최대 {self.max_hints}회까지만 사용할 수 있습니다."

        candidates = self._build_candidates()
        available = [msg for key, msg in candidates if key not in self._given_hints]

        if not available:
            return False, "더 이상 제공할 수 있는 힌트가 없습니다."

        chosen_key, chosen_msg = next(
            (key, msg) for key, msg in candidates if key not in self._given_hints
        )
        self._given_hints.add(chosen_key)
        self.hints_used += 1
        remaining = self.max_hints - self.hints_used
        return True, f"[힌트 {self.hints_used}/{self.max_hints}] {chosen_msg} (남은 힌트: {remaining}회)"

    def _build_candidates(self) -> list[tuple[str, str]]:
        total = sum(self.answer)
        first_digit = self.answer[0]
        last_digit = self.answer[-1]
        even_count = sum(1 for d in self.answer if d % 2 == 0)

        return [
            ("sum", f"정답 세 자리 숫자의 합은 {total}입니다."),
            ("first", f"정답의 첫째 자리 숫자는 {first_digit}입니다."),
            ("parity", f"정답에 포함된 짝수는 {even_count}개입니다."),
            ("last", f"정답의 마지막 자리 숫자는 {last_digit}입니다."),
        ]