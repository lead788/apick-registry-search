#!/usr/bin/env python3
"""부동산 등기 대상 검색 — 주소·건물명으로 열람 가능한 등기 대상을 검색해 고유번호·종류·상태를 표로 보여 줍니다."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from apick_lib.engine import main  # noqa: E402


def run():
    with open(os.path.join(HERE, "recipe.json"), encoding="utf-8") as fh:
        recipe = json.load(fh)
    return main(recipe, sys.argv[1:])


if __name__ == "__main__":
    sys.exit(run())
