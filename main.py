"""Friday Quick Question Overtime.

The line you'd never send your boss, drafted at the exact moment a
Friday-evening 'quick question' quietly annexes the whole weekend.
"""

import os

ENTRY = "Per my last email, the 'quick question' at 6:04 p.m. Friday became my weekend, so I am billing your calendar for emotional overtime."


def guard(entry):
    # Gate: at most 200 characters, one unsent line.
    assert 0 < len(entry) <= 200, len(entry)
    assert "6:04 p.m. Friday" in entry  # the timestamp is the evidence
    assert "\n" not in entry


def run():
    guard(ENTRY)
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    destination = "/output/entry.txt"
    with open(destination, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(destination, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    run()
