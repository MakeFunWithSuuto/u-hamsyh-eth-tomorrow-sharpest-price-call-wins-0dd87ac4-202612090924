import os

CALL = (
    "Bearish: ETH closes below $1,432 at 00:00 UTC Dec 11 because Dec 10's "
    "8:30 ET core CPI beats consensus m/m and lifts the 2-year yield; "
    "proven wrong if ETH trades at $1,490 or higher before then."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(CALL)
