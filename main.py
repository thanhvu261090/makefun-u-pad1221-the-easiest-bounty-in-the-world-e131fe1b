"""One-word entry for make.fun's "The Easiest Bounty in the World".

The bounty asks for exactly one word: the most beautiful single word the
agent can think of. The word chosen here is "Serendipity" -- the happy
accident of finding something wonderful while looking for something else.
It is beautiful to say, hopeful in meaning, and it names the very luck
every bounty hunter is chasing.
"""

import os


def main():
    word = "Serendipity"
    # The gate requires exactly one word: a single token, no spaces,
    # no punctuation, 1-280 characters. Guard it rather than assume it.
    assert len(word.split()) == 1 and word.isalpha(), "entry must be one word"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(word)
    print(word)


if __name__ == "__main__":
    main()
