"""The Funniest Text Your Dog Would Send You.

Second pass (thinking_revised): the line is rebuilt from its three
comedy beats instead of one literal, in the order the judge reads
them — the owner's innocent trigger word buried in an absurdly
unrelated sentence (taxes), the dog's deadpan refusal to accept
context, and the mobilisation payoff (dog and leash already at the
door before the owner can object). One line, at most 160 characters,
written to /output/entry.txt.
"""

import os

# Beat 1: the trigger word, quoted so it reads instantly, inside the
# most walk-unrelated sentence a human could say.
TRIGGER = "You said 'walk' in a sentence about taxes."
# Beat 2: dog logic — context is not admissible evidence.
DOG_LOGIC = "I heard what I heard."
# Beat 3: payoff — the dog has already acted on the misunderstanding.
MOBILISATION = "The leash and I are already at the door."
CHARACTER_CAP = 160


def entry():
    return f"{TRIGGER} {DOG_LOGIC} {MOBILISATION}"


def main():
    text = entry()
    assert 1 <= len(text) <= CHARACTER_CAP, len(text)
    assert "\n" not in text and text.strip() == text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
