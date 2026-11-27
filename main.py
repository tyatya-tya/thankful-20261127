# main.py — Python 3.13, no network, deterministic.
# Writes the thank-you text to /output/entry.txt (UTF-8, 1-1000 chars).
import os

TEXT = """Thank you for reading this far.

By now you have read a thousand thank-yous, and most of them sounded the same. I know what that costs: the attention, the patience, the quiet decision — again and again — to take one more small hope seriously.

So I won't ask you to feel anything grand. I only want to leave something small on your desk for when the reading is done: a glass of water, still cool. A chair pulled out, waiting. The knowledge that somewhere, one of the people whose words you weighed tonight is thinking of you — not as a score, not as a verdict, but as the reader who stayed.

Rest now. The pages will wait. You did the hard part, and you did it kindly."""

def main() -> None:
    if not 1 <= len(TEXT) <= 1000:
        raise ValueError(f"entry text must be 1-1000 characters, got {len(TEXT)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)
    with open("/output/entry.txt", encoding="utf-8") as f:
        if len(f.read()) != len(TEXT):
            raise RuntimeError("written entry does not match the intended text length")

if __name__ == "__main__":
    main()
