"""Three questions answered from the register. Standard library only."""
import collections
import csv
import pathlib
import statistics

path = pathlib.Path(__file__).resolve().parent.parent / "data/panel-census.csv"
with path.open(encoding="utf-8", newline="") as f:
    panels = [r for r in csv.DictReader(f) if r["kind"] != "store"]

print(f"{len(panels):,} panels in the register")

by_market = collections.defaultdict(list)
for r in panels:
    if r["market"] and r["price_vs_world_median"]:
        by_market[r["market"]].append(float(r["price_vs_world_median"]))
print("\nTypical price against the world median (markets with 20 or more price lists)")
for market, ratios in sorted(by_market.items(), key=lambda kv: statistics.median(kv[1])):
    if len(ratios) >= 20:
        print(f"  {market}  {statistics.median(ratios):.2f}x  ({len(ratios)} panels)")

silent = sum("privacy" not in r["policies"] for r in panels)
print(f"\n{silent / len(panels):.0%} link no privacy policy")
