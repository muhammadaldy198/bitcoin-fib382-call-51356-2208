import os

ENTRY = (
    "$51,356 at 21:00 WIB 5 Dec 2026. Quantum flush $2.64B washed to "
    "Kraken low $50,019; spot $51,118 sits below VWAP $51,517 with Fear 6, "
    "so bounce caps at 38.2% retrace of $50,019-$53,518 = $51,356. "
    "Wrong if hourly close below $50,019."
)

# One number, one case: capped bounce, tight invalidation.
def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
