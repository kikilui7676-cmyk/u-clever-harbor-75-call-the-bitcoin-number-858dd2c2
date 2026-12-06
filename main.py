import os

ENTRY = "$43,400. The NSA/CISA quantum warning of Dec 2 set off a $3.8B liquidation cascade to $40,833, and with leveraged longs flushed out, buyers hold the recovery at $43,400."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
