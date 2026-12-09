"""Entry for 'Small Refactor, 214 Files, One Line'.

Writes the chosen one-line commit message to /output/entry.txt.
The joke: a trivial rename (`data` -> `data2`) somehow touched
214 files, the diff stats are absurdly large for it, and the
cheerful sign-off admits nothing while begging reviewers not
to actually look at the diff.
"""

ENTRY = (
    "refactor: renamed `data` to `data2`; 214 files, +3,841/-3,839. "
    "No behavior change. Please do not diff this. ✨"
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140


def render() -> str:
    """Return the entry text, guaranteed to fit the gate.

    Collapses any stray whitespace runs so the result is always
    exactly one line with no trailing newline, then enforces the
    1..140 character window the scorer checks.
    """
    text = " ".join(ENTRY.split())
    if not text:
        raise ValueError("entry must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, limit is {MAX_CHARS}")
    return text


def main() -> None:
    text = render()
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
