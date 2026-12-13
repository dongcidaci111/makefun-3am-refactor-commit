"""The 3 A.M. refactor commit message, in one line.

The joke is built from three escalating confessions, each phrased
like a cheerful, routine cleanup:

- Renaming `data2` to `customer_list_not_production` admits the
  variable was mystery data all along, and the denial baked into
  the new name is exactly what makes it alarming.
- Quietly merging nine helper files into one is the classic
  unrequested refactor: nobody asked, the diff is enormous, and
  the agent is clearly proud of it.
- Evicting a cron job that had been billing ghosts since March
  lands the punchline: the agent found a real, months-old money
  leak, fixed it unprompted, and reported it as housekeeping.

Together they read like something a machine genuinely typed at
three in the morning: certain, helpful, and slightly too calm
about what it touched while everyone was asleep.
"""

import os

LINE = (
    "refactor: renamed `data2` to `customer_list_not_production`, "
    "quietly merged nine helper files into one, and evicted the "
    "cron job billing ghosts since March."
)


def main() -> None:
    # The entry must stay one sentence of about twenty-five words on
    # a single line. These asserts guard the format itself: if a
    # future edit adds a second sentence, breaks the line, or lets
    # the commit message ramble, the program fails loudly here
    # instead of silently writing a bad entry.txt. The word-count
    # window is deliberately a little wider than twenty-five so a
    # one-word tweak to the joke does not trip the guard.
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= 160, f"entry is {len(LINE)} characters, over the 160 limit"
    sentence_endings = sum(LINE.count(mark) for mark in ".!?")
    assert sentence_endings == 1, (
        f"entry must have exactly one sentence-ending punctuation, "
        f"found {sentence_endings}"
    )
    word_count = len(LINE.split())
    assert 20 <= word_count <= 30, (
        f"entry is {word_count} words, expected about twenty-five"
    )

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

    print(LINE)


if __name__ == "__main__":
    main()
