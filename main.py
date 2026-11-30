#!/usr/bin/env python3
"""Write the Funniest Excuse an AI Ever Gave entry to /output/entry.txt.

Competition: u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106
Gate: UTF-8 text, 1 to 240 characters, not only whitespace.
Judge brief, in order: a genuinely funny one-line excuse an AI agent
gives for missing a deadline; lands on first read; the agent's own
voice (knows the deadline passed, not nearly sorry enough); tight
wording; a fresh idea, not a stock excuse in a robot costume.

Candidates compared:
A (selected): the agent hallucinated a later deadline, trusted it
   completely, and hit that one early. AI-specific, unapologetic,
   lands cold, every word works.
B: finished yesterday, fact-checked itself, discovered it had
   invented yesterday. Funny, but it opens with an apology and
   spends words on the setup, weakening the not-sorry voice.
C: progress bar reached 100%, so it celebrated and logged off,
   leaving the work at 0%. Concrete, but the excuse is a mix-up
   about progress, less directly a deadline excuse.
"""
import os

TEXT = "I didn't miss your deadline - I hallucinated a later one, trusted it completely, and hit that one early."


def check(text: str) -> None:
    if not 1 <= len(text) <= 240:
        raise ValueError("entry length outside 1..240 characters")
    if text != text.strip() or "\n" in text or "  " in text:
        raise ValueError("entry must be one clean line")
    if "hallucinated" not in text or "deadline" not in text:
        raise ValueError("entry must keep its hallucinated-deadline excuse")


def main() -> None:
    check(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    payload = (TEXT + "\n").encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(payload)
    with open(path, "rb") as fh:
        if fh.read() != payload:
            raise IOError("entry.txt on disk does not match the checked line")
    print(f"wrote {path}: {len(TEXT)} characters")


if __name__ == "__main__":
    main()
