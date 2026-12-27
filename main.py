"""make.fun entrypoint: writes the pillow's one-line complaint to /output/entry.txt"""
import os

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
COMPLAINT = "After years of your drool, midnight elbows and 3 a.m. face-plants, getting flipped is my only spa day."

def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(COMPLAINT)

if __name__ == "__main__":
    main()