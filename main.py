import os

# Forgetting to reply: the reply happened, just to the wrong audience.
# Draft note: reading in the shower is where replies go to be drafted.
# Answering the shampoo out loud makes the mistake physical.
# Filed as sent is the brain's paperwork error, stated deadpan.
# One sentence, excuse first, punchline last.
# Revision: filed as sent ends it; no extra explanation.
TEXT = (
    "Sorry, I read your text in the shower, answered it out loud to "
    "the shampoo, and my brain filed that as sent."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
