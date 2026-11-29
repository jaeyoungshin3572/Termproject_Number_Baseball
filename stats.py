"전적 저장 및 통계 계산 모듈 (stats.json 사용)."

import json
from pathlib import Path

STATS_FILE = Path("stats.json")


def load_stats(filepath: Path = STATS_FILE) -> dict:
    """전적 파일을 읽어 딕셔너리로 반환합니다. 없으면 기본 구조를 반환합니다."""
    raise NotImplementedError


def record_game(won: bool, attempts: int, filepath: Path = STATS_FILE) -> dict:
    """게임 결과(승/패, 시도 횟수)를 기록하고 갱신된 전적을 반환합니다."""
    raise NotImplementedError


def format_stats(stats: dict) -> str:
    """전적 딕셔너리를 바탕으로 승률과 평균 시도 횟수 문자열을 반환합니다."""
    raise NotImplementedError