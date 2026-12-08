"""Write a compact, repeatable formula for AI Shorts (max 280 characters) to /output/entry.txt.

Hook template, caption system, retention beat map and tool chain, applied beat by beat to the example Short."""

import os

LINE = "HOOK 0-2s: alarm 06:00, +$41, 'MY AI TRADED WHILE I SLEPT' — loop: how? CAPS: word-by-word bold yellow low, $ green. BEATS 0-8 alarm/balance, 8-16 agent 02:00/03:30/05:00, 16-24 one fail, 24-30 balance + 'red day?' Re-hook 15s. TOOLS: CapCut captions, ElevenLabs, 9:16, cut 1.5s."

MAX_CHARS = 280


def main():
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert LINE == LINE.strip()
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
