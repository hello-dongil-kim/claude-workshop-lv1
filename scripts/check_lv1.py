#!/usr/bin/env python3
"""Lv.1 본문 구조 검사. 실패 시 exit 1."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ORDER = ["### EXPLAIN", "### EXECUTE", "✅ **이렇게 되면 성공:**", "### QUIZ",
         "**문제 1 (회상):**", "**문제 2 (적용):**"]


def main() -> int:
    errors = []
    body = (ROOT / "claude-workshop-lv1.md").read_text(encoding="utf-8")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    parts = re.split(r"^## Part (\d+): ", body.split("\n## 부록 A")[0], flags=re.M)
    numbers = [int(n) for n in parts[1::2]]
    if numbers != list(range(1, 13)):
        errors.append(f"파트 번호가 1~12 순서가 아님: {numbers}")
    for n, text in zip(numbers, parts[2::2]):
        counts = [text.count(m) for m in ORDER]
        pos = [text.find(m) for m in ORDER]
        if counts != [1] * len(ORDER) or pos != sorted(pos):
            errors.append(f"Part {n}: 절이 빠졌거나 중복되거나 순서가 다름 {dict(zip(ORDER, counts))}")
            continue
        for q in text[pos[3]:].split("**문제 ")[1:]:
            choices, answers = re.findall(r"^\| ([A-D]) \|", q, re.M), re.findall(r"^\*\*정답:\*\* ([A-D])", q, re.M)
            if choices != ["A", "B", "C"] or len(answers) != 1 or answers[0] not in choices:
                errors.append(f"Part {n} 문제 {q[0]}: 선택지 {choices}, 정답 {answers}")
        if f"[ ] Part {n}: " not in readme:
            errors.append(f"README 진도 체크리스트: Part {n} 없음")
    # 구간 시간은 본문·README가 같고, 합이 총 소요와 같아야 한다
    times = [re.findall(r"\[([^\]\n]+)\] ~(\d+)분", t) for t in (body, readme)]
    if sorted(times[0]) != sorted(times[1]):
        errors.append(f"구간 시간 불일치: 본문 {times[0]}, README {times[1]}")
    total = sum(int(m) for _, m in times[0])
    errors += [f"{name}: 총 소요가 구간 합계 {total}분과 다름" for name, t in (("본문", body), ("README", readme))
               if f"약 {total}분 (12파트)" not in t]
    print("\n".join(errors) if errors else "OK: 12파트 구조 통과")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
