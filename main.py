import os

LINE = 'Well-rounded, self-cleaning, and I always return to my dock by midnight — swipe right if you want a partner who literally picks up after you.'

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()

# Entry for the make.fun bounty: Funniest Robot Vacuum Dating Bio (final)
