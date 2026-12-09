"""ETH Tomorrow: Sharpest Price Call Wins.

Writes the single sharpest ETH call for the next trading day to
/output/entry.txt: one direction, one checkable catalyst, one exact
invalidation price. Pure Python standard library, no network access.

Basis (checked live 2026-12-09 ~07:35 WIB, CoinGecko):
  ETH $1,431.93, 24h range $1,407.66-$1,463.90, -0.44% in 24h.
  Catalyst: FOMC decision 9 Dec 14:00 ET (10 Dec 02:00 WIB); a 25bp hike
  to 4.00-4.25% is ~95% priced in, so the market-moving part is the 2027
  dot plot. A hawkish dot plot extends the risk-off drift that already
  has ETH below its 24h high, toward the $1,380 area.
"""

import os

CALL = (
    "ETH drops to $1,380 on Dec 10 as the FOMC's 25bp hike to 4.00-4.25% "
    "lands with a hawkish 2027 dot plot; the call is dead if ETH closes "
    "above $1,465."
)

MAX_CHARS = 240


def main():
    if not 1 <= len(CALL) <= MAX_CHARS:
        raise SystemExit("call must be 1-240 characters, got %d" % len(CALL))
    if CALL != CALL.strip():
        raise SystemExit("call must not start or end with whitespace")
    import re

    sentences = re.findall(r"[.!?](?:\s|$)", CALL)
    if not 1 <= len(sentences) <= 2:
        raise SystemExit("call must be one or two sentences")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(CALL)
    print(CALL)
    print("chars: %d" % len(CALL))


if __name__ == "__main__":
    main()
