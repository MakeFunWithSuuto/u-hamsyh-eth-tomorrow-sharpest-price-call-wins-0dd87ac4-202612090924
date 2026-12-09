import os

CALL = (
    "Bearish: ETH closes Dec 10 below $1,432 as the 8:30 ET November CPI "
    "print, a day after the Dec 9 FOMC, comes in hot and lifts yields. "
    "Proven wrong if ETH trades at $1,468 or higher before the close."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(CALL)
