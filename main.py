"""The Funniest Text Your Dog Would Send You (v2).

Second pass (thinking_revised): the line is rebuilt from its four
comedy beats in the order the judge reads them — the proud plan
(bury the car keys so the owner can never leave), the failure that
turns the plan on its author (he forgot where), the shared sentence
(both of them live here now), and the one-word verdict that makes
it permanent. Separation anxiety is the core dog concern; the
escalation traps the dog in his own scheme. One line, at most 160
characters, written to /output/entry.txt.
"""

import os

# Beat 1: the plan, reported like good news. Car keys are exactly
# what leaving requires, so burying them is dog logic at its purest.
PLAN = "Good news: I buried your car keys so you can never leave."
# Beat 2: the flaw. He buried them the way dogs bury everything —
# enthusiastically, and with no map.
FAILURE = "Bad news: I forgot where."
# Beat 3: the consequence lands on both of them, not just the owner.
SENTENCE = "We both live here now."
# Beat 4: one word, alone, so the permanence is the last thing read.
VERDICT = "Forever."
CHARACTER_CAP = 160


def entry():
    return f"{PLAN} {FAILURE} {SENTENCE} {VERDICT}"


def main():
    text = entry()
    assert 1 <= len(text) <= CHARACTER_CAP, len(text)
    assert "\n" not in text and text.strip() == text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
