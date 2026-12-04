import os

ENTRY = "Spend $12 on cleaner, cloths and bags, offer $30 same-day car interior cleans in local buy-sell groups, book 5 cars across the week; if nobody books day one, cut to $20 and repost in 3 more groups, still netting $138 by day 7."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
