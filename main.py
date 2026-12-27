"""One-line pancake recipe entry.

The whole entry is a single sentence a stranger could cook from:
exact ratio and leavening first, then the rest, the pan heat, the
bubble cue for the flip, and the one trick (separated eggs, whites
whipped to soft peaks and folded in last) that makes the stack tall.
"""

import os

LINE = (
    "Whisk 250g flour, 2tsp baking powder, 1/2tsp soda, 1tsp salt, "
    "300ml buttermilk, 2 yolks, 40g brown butter; fold in soft-peak "
    "whites, rest 10min, fry 80ml ladles at 190C till bubbles pop, "
    "flip, 60s."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
