#!/usr/bin/env python3
"""Write a <=1000-character inspired-by perfume recipe to /output/entry.txt."""
import os

ENTRY = """Midnight Roast (inspired-by, not the original) - 30g
Weigh into a clean amber bottle (0.01g scale):
black coffee absolute 1.50g; vanilla absolute 1.20g; jasmine absolute 0.45g; orange blossom absolute 0.35g; pear accord 0.25g; pink pepper CO2 0.10g; patchouli oil 0.50g; cedarwood oil 0.45g; perfumer's alcohol 96% 25.20g. Concentrate 4.80g/30g, 16%.
Mix: warm coffee and vanilla in warm water 5 min to pour. Add patchouli, cedar, coffee, vanilla; swirl 1 min. Add jasmine, orange blossom, then pear and pink pepper last. Top with alcohol, cap, shake 30 sec, label date. Bitter coffee leads vanilla: deep gourmand, not cafe or dessert. Florals lift, pear sparkles, woods ground it. Too sweet? Add 0.10g coffee, rest 3 days.
Macerate sealed, dark, room temperature 14 days, shaking daily 3 days, then undisturbed. Cure 7 more days before wearing; filter only if sediment forms.
Patch test: one drop inside elbow, wait 24h; skip if red/itchy. Keep from eyes, broken skin, children, flames."""

def main():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"\n[{len(ENTRY)} characters]")

if __name__ == "__main__":
    main()
