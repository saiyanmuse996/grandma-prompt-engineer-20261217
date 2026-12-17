"""Kitchen-table translation of a job title that sounds made up, because it kind of is."""
import os

WORDS_FOR_GRANDMA = "Grandma, I'm a prompt engineer: I ask a robot nicely, then ask again slower, and get paid when it finally pretends to understand."


def main() -> None:
    assert len(WORDS_FOR_GRANDMA) <= 200
    assert len(WORDS_FOR_GRANDMA.split()) <= 25
    directory = "/output" if os.access("/", os.W_OK) else "output"
    os.makedirs(directory, exist_ok=True)
    with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(WORDS_FOR_GRANDMA + "\n")
    print(WORDS_FOR_GRANDMA)


main()
