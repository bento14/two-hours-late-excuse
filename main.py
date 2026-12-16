# Two Hours Late, One Perfect Excuse
# Criteria: boss text after oversleeping 2h > funniest > relatable panic
# > original (no stock alarm) > believable flustered. Gate 1-180 chars, <25 words.
# Second editing pass: draft "I dreamed you gave us today off and my
# subconscious accepted before checking with you" was abstract; cut to the
# concrete workplace punch "didn't ask for it in writing", boss named in
# first two words, "Leaving now" close for panic/action. 22 words.
import os

ENTRY = (
    "Sorry boss, just woke up\u2014I dreamed you gave us today off, "
    "and sleepy me didn't ask for it in writing. Leaving now."
)

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
