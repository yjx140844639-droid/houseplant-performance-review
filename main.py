"""Houseplant performance review, written to entry.txt at runtime."""
import os

LINE = "Review: watering is sporadic, light placement is aspirational, two leaves yellowed under his leadership — meets expectations, mostly by not dying first."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
