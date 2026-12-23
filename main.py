"""Write the Santal-inspired kitchen formula to /output/entry.txt (1-1000 chars)."""

import os

# 10.00g concentrate (top 1.00 + heart 4.85 + base 4.15), diluted to 20% EDP.
FORMULA = """Creamy kitchen Santal, inspired-by Santal 33, not affiliated. 10.00g concentrate, 20% EDP: 10.00g + 40.00g perfumer's alcohol.
TOP (1.00g): cardamom 0.65g; violet accord 0.35g.
HEART (4.85g): sandalwood accord 2.85g; Sandalore 0.75g; iris accord 0.50g; papyrus accord 0.75g.
BASE (4.15g): cedarwood 1.10g; leather accord 0.55g; Iso E Super 0.85g; ambroxan 0.30g; white musk 0.85g; amber accord 0.50g.
Weigh into amber glass, base first, top last; swirl, rest 24h, add alcohol. Macerate sealed/dark 4 weeks, shake daily week 1, weekly after; rest 2 days, filter, bottle.
Patch-test inner elbow, wait 24h; discontinue if irritation. Avoid eyes/broken skin; flammable until dry. Check supplier IFRA leave-on limits before use."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
