import json
from pathlib import Path

STATS_FILE = Path(__file__).resolve().parent / "stats.json"


def _default_stats() -> dict[str, int | float]:
    return {
        "games_played": 0,
        "wins": 0,
        "losses": 0,
        "total_attempts": 0,
        "best_attempts": 0,
    }


def load_stats(path: Path = STATS_FILE) -> dict[str, int | float]:
    if not path.exists():
        return _default_stats()

    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return _default_stats()

    base = _default_stats()
    for key in base:
        if key in data and isinstance(data[key], (int, float)):
            base[key] = data[key]
    return base


def save_stats(stats: dict[str, int | float], path: Path = STATS_FILE) -> None:
    path.write_text(json.dumps(stats, ensure_ascii=False, indent=2), encoding="utf-8")


def record_game(won: bool, attempts: int, path: Path = STATS_FILE) -> dict[str, int | float]:
    stats = load_stats(path)
    stats["games_played"] = int(stats["games_played"]) + 1
    stats["total_attempts"] = int(stats["total_attempts"]) + attempts

    if won:
        stats["wins"] = int(stats["wins"]) + 1
        current_best = int(stats["best_attempts"])
        if current_best == 0 or attempts < current_best:
            stats["best_attempts"] = attempts
    else:
        stats["losses"] = int(stats["losses"]) + 1

    save_stats(stats, path)
    return stats


def format_stats(stats: dict[str, int | float]) -> str:
    games = int(stats.get("games_played", 0))
    wins = int(stats.get("wins", 0))
    losses = int(stats.get("losses", 0))
    total_attempts = int(stats.get("total_attempts", 0))
    best_attempts = int(stats.get("best_attempts", 0))

    win_rate = (wins / games * 100) if games > 0 else 0.0
    avg_attempts = (total_attempts / games) if games > 0 else 0.0
    best_text = f"{best_attempts}회" if best_attempts > 0 else "-"

    return (
        f"[전적] 총 {games}전 {wins}승 {losses}패 | 승률: {win_rate:.1f}% | "
        f"평균 시도: {avg_attempts:.1f}회 | 최소 시도: {best_text}"
    )