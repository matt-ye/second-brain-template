#!/usr/bin/env python3
"""檢查 cards/ 底下所有卡片的格式。給不會在存檔後自動檢查的 AI 工具用，人也可以自己跑。

用法（在知識庫資料夾的終端機）：
    Windows：python scripts/check_cards.py
    Mac：    python3 scripts/check_cards.py

規則和存檔後自動檢查完全相同（直接呼叫 validate_md_write.py 的 check）。
全部通過回傳 0；有問題回傳 1 並逐檔列出。
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from validate_md_write import check  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent


def main():
    # Windows 主控台預設不是 UTF-8，中文檔名會變亂碼
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    cards = sorted((ROOT / "cards").rglob("*.md"))
    bad = 0
    for card in cards:
        result = check(str(card), str(ROOT))
        if result and result[1]:
            bad += 1
            print("✗ " + result[0])
            for issue in result[1]:
                print("   - " + issue)
    print("檢查 %d 張卡：%d 張通過，%d 張有問題。" % (len(cards), len(cards) - bad, bad))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
