# What Your Rice Cooker Has Been Waiting to Say: one line as what the entrant's rice cooker would say after years of watching from the counter, for the make.fun competition.
# The grievance is specific: three years of instant noodles, watched from the counter.
# The program writes the entry text to /output/entry.txt.
import os

TEXT = "You bought me to cook rice, then spent three years eating instant noodles in front of me. I am a rice cooker, not a therapist."
LIMIT = 140


def entry():
    text = TEXT.strip()
    assert text, "entry text must not be empty"
    assert len(text) <= LIMIT, f"entry is {len(text)} chars, limit {LIMIT}"
    return text


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry())


if __name__ == "__main__":
    main()
