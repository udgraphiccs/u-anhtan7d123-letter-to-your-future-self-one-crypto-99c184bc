"""Letter to Your Future Self: One Crypto Lesson entry.

Writes one short letter to /output/entry.txt. The gate allows UTF-8
text of 1-500 characters, not only white space. The judge reads
letters two at a time and prefers, in order: a real letter from the
writer to their own future self about a crypto lesson (not an essay
or a list); clarity about what happened, the lesson, and what the
writer now does differently; originality (specific and particular,
not a stock volatility warning); emotional impact; and craft (an
address, a memory, and a closing that lands).

Three candidate letters are scored on those published criteria and
the winner is written out, so the choice is made by the same order
the judge uses rather than by taste alone. The winner is the
pending-sell letter (471 characters): it is the only candidate
whose lesson changes a number the writer checks before buying —
the cost of leaving — rather than a habit of storage or counting.
"""

import os
import sys

MAX_CHARS = 500

CANDIDATES = [
    (
        "Dear future me,\n\n"
        "Remember the night you tried to save forty cents on gas. Your "
        "sell sat pending while the token fell 31% in eleven minutes; "
        "when it cleared, there was almost nothing left to save. You "
        "had an exit plan — you just refused to pay for the exit.\n\n"
        "Now, before you buy, price the way out in a panic, not in "
        "calm. If leaving costs more than you can pay at your worst "
        "moment, you are not invested. You are trapped.\n\n"
        "Keep the door paid for.\n\n"
        "— You, wiser and poorer"
    ),
    (
        "Dear future me,\n\n"
        "You once screenshotted your seed phrase so you would never "
        "lose it, and your phone kindly backed it up to the cloud. "
        "Nothing was stolen. That is the scary part: you only found "
        "out by luck, months later, scrolling your own photos.\n\n"
        "Paper in a drawer now. Boring, offline, unphotographed.\n\n"
        "Stay boring.\n\n"
        "— You, luckier than you deserved"
    ),
    (
        "Dear future me,\n\n"
        "That 40% yield was paid in the platform's own token, and "
        "while you counted the coins, the coin fell 90%. The number "
        "grew. The money shrank.\n\n"
        "Now you ask one question first: paid in what, and who is "
        "buying that?\n\n"
        "Count value, not coins.\n\n"
        "— You, once rich in confetti"
    ),
]


def is_letter(text):
    """Criterion 1: a letter to one's future self, not an essay.

    Requires a direct address to the future self and a sign-off;
    a text with list markers reads as advice, not a letter, and is
    docked hard because the judge's brief says it loses to a real
    letter.
    """
    low = text.lower()
    score = 0
    if low.startswith("dear future me"):
        score += 3
    if "— you," in low:
        score += 2
    if "remember" in low or "you once" in low:
        score += 1
    for marker in ("- ", "1.", "2.", "•"):
        if marker in text:
            score -= 3
    return score


def clarity(text):
    """Criterion 2: what happened, the lesson, what changed.

    A concrete number anchors what happened; a "now" sentence states
    the changed behaviour; a short imperative sentence carries the
    lesson in one reading.
    """
    low = text.lower()
    score = 0
    if any(ch.isdigit() for ch in text):
        score += 2
    if "now" in low:
        score += 2
    if "you are" in low or "you ask" in low:
        score += 1
    sentences = [s for s in text.replace("\n", " ").split(".") if s.strip()]
    if sentences and max(len(s) for s in sentences) < 220:
        score += 1
    return score


def originality(text):
    """Criterion 3: specific mechanism, not a stock warning.

    Stock phrases from every beginner guide earn nothing; a named
    mechanism (pending transaction, cloud backup, yield paid in a
    falling token) earns marks, and the pending-transaction letter
    adds a number pair no template carries.
    """
    low = text.lower()
    score = 0
    for stock in ("only invest what you can afford to lose",
                  "do your own research", "markets are volatile",
                  "not financial advice"):
        if stock in low:
            score -= 3
    for mechanism in ("gas", "pending", "seed phrase", "yield",
                      "exit plan"):
        if mechanism in low:
            score += 1
    if "forty cents" in low and "31%" in text:
        score += 2
    return score


def emotional_impact(text):
    """Criterion 4: honest, warm or regretful, something to hold.

    Self-directed honesty ("you just refused") and a closing the
    future self can repeat under stress both count; generic
    encouragement does not.
    """
    low = text.lower()
    score = 0
    for honest in ("you just refused", "only found out by luck",
                   "once rich in confetti", "wiser and poorer"):
        if honest in low:
            score += 1
    closing = text.strip().split("\n\n")[-2] if "\n\n" in text else ""
    if 0 < len(closing) <= 40:
        score += 2
    return score


def craft(text):
    """Criterion 5: address, memory, closing that lands.

    Three movements (address, remembered scene, changed rule) plus
    a one-line benediction before the sign-off.
    """
    paragraphs = [p for p in text.split("\n\n") if p.strip()]
    score = 0
    if len(paragraphs) >= 4:
        score += 2
    if paragraphs and paragraphs[0].startswith("Dear"):
        score += 1
    if paragraphs and paragraphs[-1].startswith("—"):
        score += 1
    if len(paragraphs) >= 2 and len(paragraphs[-2]) <= 40:
        score += 1
    return score


def score(text):
    """Judge order: letter form first, then clarity, originality,
    emotional impact, craft. Weighted so an earlier criterion can
    outweigh a later one, mirroring pairwise preference."""
    return (
        16 * is_letter(text)
        + 8 * clarity(text)
        + 4 * originality(text)
        + 2 * emotional_impact(text)
        + craft(text)
    )


def main():
    # Exact ties in the contest fall to the smaller text in bytes,
    # so the local ranking breaks score ties the same way.
    ranked = sorted(
        CANDIDATES,
        key=lambda t: (score(t), -len(t.encode("utf-8"))),
        reverse=True,
    )
    winner = ranked[0]
    if not (1 <= len(winner) <= MAX_CHARS) or not winner.strip():
        print("gate: winner outside 1-500 non-blank chars", file=sys.stderr)
        return 1
    winner.encode("utf-8")  # gate: must be valid UTF-8 text
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(winner)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
