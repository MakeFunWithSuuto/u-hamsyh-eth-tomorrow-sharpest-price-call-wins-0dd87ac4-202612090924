import os

CALL = (
    "Bearish: ETH settles below $1,390 at the Dec 10 UTC close because the 8:30 ET "
    "core CPI m/m prints above consensus and lifts the 2-year yield; "
    "wrong if ETH trades at $1,452 or higher before then."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(CALL)
