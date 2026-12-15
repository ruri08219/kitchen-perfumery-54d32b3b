import os

ENTRY = """La Vie Inspired-By Perfume (30g)
Original blend from public notes, not the proprietary formula. Weigh on a 0.1g scale; all amounts are 0.5g steps.
Top: blackcurrant 1.0g, pear 1.0g
Heart: iris 0.5g, jasmine 0.5g, orange blossom 0.5g
Base: praline 1.0g, vanilla 1.0g, patchouli 0.5g, tonka bean 0.5g
Carrier: perfumer's alcohol 23.5g
Total: 30.0g (oils 6.5g + alcohol 23.5g), 30ml spray bottle.
1. Weigh base, heart, and half the top (0.5g blackcurrant + 0.5g pear) into the bottle.
2. Add alcohol, cap, shake 1 minute.
3. Macerate 7 days in a dark cupboard; shake 10 seconds daily.
4. Day 7: add other 0.5g + 0.5g top, shake 30 seconds, rest 24h. Late top keeps fruity sparkle over the sweet base.
Safety: patch-test on inner elbow, wait 24h before wearing; keep from flame and eyes.
"""

OILS_G = [1.0, 1.0, 0.5, 0.5, 0.5, 1.0, 1.0, 0.5, 0.5]
ALCOHOL_G = 23.5


def check_gate(text):
    """Mirror the sealed gate: UTF-8 text of 1-800 chars, not only whitespace."""
    if not text.strip():
        raise SystemExit("gate: entry is only whitespace")
    if not 1 <= len(text) <= 800:
        raise SystemExit(f"gate: entry is {len(text)} chars, outside 1-800")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    total = sum(OILS_G) + ALCOHOL_G
    if abs(total - 30.0) > 1e-9:
        raise SystemExit(f"gate: grams sum to {total}, not the stated 30.0g")


check_gate(ENTRY)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY, end="")
