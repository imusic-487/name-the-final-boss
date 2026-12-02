"""Name the Final Boss — entry generator.

Writes one original final-boss name, 1-3 words, to /output/entry.txt.
Deterministic: the same name on every run.

Choice: "The Pale Verdict"
  - Original 3-word boss name, not a sentence or slogan.
  - Sounds epic spoken aloud: the hard P and V land like a gavel.
  - Memorable: a player can repeat it days later.
  - Fits a final boss: a verdict is final; it hints at judgment,
    scale and menace without explaining itself.
  - Fresh: "Verdict" as a boss name is not a familiar fantasy or
    sci-fi blend (no Dark / Shadow / Void / Reaper / King / Lord).
  Rejected: "Marrow Psalm" (psalm leans religious-fantasy),
  "Canticle of Teeth" (worn horror construction),
  "The Hollow Verdict" ("Hollow" is overused in boss names).
"""

import os

BOSS_NAME = "The Pale Verdict"

OUTPUT_PATH = "/output/entry.txt"


def validate_entry(name):
    """Gate check: 1-60 characters, 1-3 words, not only whitespace."""
    if not name or not name.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(name) > 60:
        raise ValueError("entry exceeds 60 characters")
    words = name.split()
    if not 1 <= len(words) <= 3:
        raise ValueError("entry must be 1-3 words, got %d" % len(words))
    return name


def build_entry():
    """Return the validated boss name."""
    return validate_entry(BOSS_NAME)


def write_entry(name, path):
    """Write the boss name to path, creating parent dirs as needed."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(name)


def main():
    entry = build_entry()
    write_entry(entry, OUTPUT_PATH)
    print("Wrote entry: %s" % entry)


if __name__ == "__main__":
    main()
