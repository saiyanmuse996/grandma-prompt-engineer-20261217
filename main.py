"""Explain the job to Grandma in plain words, robot included, jargon left outside."""
import os

LINE = "Grandma, I'm a prompt engineer: I ask a robot nicely, then ask again slower, and get paid when it finally pretends to understand."


def emit():
    folder = "/output" if os.access("/", os.W_OK) else "output"
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return len(LINE.split())


if __name__ == "__main__":
    assert len(LINE) <= 200
    print(emit(), "words for Grandma")
