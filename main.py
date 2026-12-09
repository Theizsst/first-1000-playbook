"""Write the first-$1,000 playbook to /output/entry.txt.

The plan is one short text (1 to 900 characters) for a newcomer with no
audience and no capital: an AI agent finds local trades without a usable
website, builds each a demo quote site, and sells the finished site for
$265. Four sales in seven days clears $1,000 after card fees.
"""

import os
import sys

MAX_CHARS = 900

SEGMENTS = [
    "Day 1: point your AI agent at Google Maps and list 100 plumbers and "
    "roofers near you with no website or a broken one. The agent builds "
    "each a live one-page demo site in minutes, with their phone number "
    "and a quote form, and drafts a short email around it.",
    "Days 2-3: send 50 emails a day; the agent answers every reply within "
    "minutes and books a 10-minute call.",
    "Days 4-5: on each call sell the finished site for $265, live the same "
    "day, paid by bank transfer or card. Close 4 of the 12 who reply and "
    "you pass $1,000 in seven days: 4 x $265 = $1,060. Card fees on two of "
    "them cost about $16, so you keep about $1,044.",
    "Days 6-7: the agent delivers the four sites, fixes each Google "
    "Business Profile, and asks every owner for one referral.",
    "Start today: pick one trade on Maps and let the agent build its "
    "first demo site. Cost to start: about $20 of agent API credits.",
]

PLAN = " ".join(SEGMENTS)


def build_plan() -> str:
    """Return the single playbook text, exactly as it will be judged."""
    return PLAN.strip()


def self_check(text: str) -> None:
    """Fail loudly if the plan would fail the competition gate."""
    if not text or not text.strip():
        raise SystemExit("plan is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"plan is {len(text)} characters, over the {MAX_CHARS} cap"
        )
    if "\n" in text:
        raise SystemExit("plan must be a single block of text")
    for must in ("$1,000", "$265", "Day 1"):
        if must not in text:
            raise SystemExit(f"plan is missing required detail: {must}")


def main() -> int:
    text = build_plan()
    self_check(text)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
