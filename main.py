"""숫자야구 터미널 게임 진입점."""

from engine import generate_answer, score_guess, validate_guess
from hint import HintManager
from stats import format_stats, record_game

MAX_ATTEMPTS = 9


def play_one_round() -> None:
    answer = generate_answer()
    hint_manager = HintManager(answer=answer, max_hints=3)
    attempts_used = 0

    print("=== 숫자야구 (3자리 / 최대 9회) ===")

    while attempts_used < MAX_ATTEMPTS:
        user_input = input(
            f"\n[{attempts_used + 1}회차] 숫자를 입력하세요 (또는 'hint' 입력): "
        ).strip()

        if user_input.lower() == "hint":
            ok, msg = hint_manager.get_hint()
            print(msg)
            continue

        is_valid, err_msg = validate_guess(user_input)
        if not is_valid:
            print(err_msg)
            continue

        attempts_used += 1
        guess_digits = [int(ch) for ch in user_input]
        strikes, balls = score_guess(answer, guess_digits)

        if strikes == 3:
            print(f"결과: 3S! 정답입니다! ({attempts_used}회 만에 성공)")
            updated = record_game(won=True, attempts=attempts_used)
            print(format_stats(updated))
            return

        print(f"결과: {strikes}S {balls}B | 남은 기회: {MAX_ATTEMPTS - attempts_used}회")

    answer_str = "".join(str(d) for d in answer)
    print(f"\n기회를 모두 소진했습니다! 정답은 {answer_str}입니다.")
    updated = record_game(won=False, attempts=MAX_ATTEMPTS)
    print(format_stats(updated))


def main() -> None:
    while True:
        play_one_round()
        again = input("\n게임을 다시 시작하시겠습니까? (y/n): ").strip().lower()
        if again != "y":
            print("게임을 종료합니다.")
            break


if __name__ == "__main__":
    main()