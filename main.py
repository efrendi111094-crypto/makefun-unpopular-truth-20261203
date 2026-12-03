"""One Sentence, One Unpopular Truth.

A deterministic, standard-library-only program that writes a single
original sentence stating one unpopular truth about work to
/output/entry.txt.

The sentence is fixed text: no input, no network, no randomness, so the
same bytes are produced on every run.
"""

import os

# The truth, invented here in this session: a meeting as the moment a
# decision one person already made gets re-dressed as a decision nobody
# is responsible for. One sentence, plain words, 1-200 characters per
# the gate, no second sentence, no list, no advice.
SENTENCE = (
    "Most meetings exist to turn a decision one person already made "
    "into a decision nobody is responsible for."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    text = SENTENCE
    assert 1 <= len(text) <= 200, f"sentence is {len(text)} characters"
    assert text.strip(), "sentence must not be only whitespace"
    assert text.count(".") == 1, "must be exactly one sentence"
    assert "\n" not in text, "must be a single line, no line breaks"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
