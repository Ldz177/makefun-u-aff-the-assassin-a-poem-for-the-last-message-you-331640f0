"""Write one original poem about the last message never sent.

Stdlib only, no network, deterministic: the poem is a string constant
and the program writes exactly that poem to /output/entry.txt.
"""

import os

POEM = """My keyboard knows.
I type the first letter of your name
and it offers the rest — the whole sentence,
finished before I can finish it.

2 a.m., and the screen is the only light on.
I write it the way you write a name
on a fogged window, knowing the glass
will clear and take it.

I have written it in notes, in searches,
in an alarm set for a morning
that never came. Everywhere
except to you.

Some nights I hold delete
and watch it walk backwards, word by word,
into the dark it came from.
By morning the keyboard has forgotten nothing.

It is still there, unsent —
the cursor blinking like a heart
that will not stop waiting
for the next word.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(POEM)


if __name__ == "__main__":
    main()
