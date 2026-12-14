"""Sunlit Rose: an inspired-by Coco Mademoiselle DIY perfume recipe."""

import os

RECIPE = (
    "Sunlit Rose (inspired by Coco Mademoiselle) - 30 ml spray\n"
    "Need: 30 ml dark spray bottle, funnel, 27 ml perfumer's alcohol "
    "(or jojoba roll-on), essential oils; lychee/white-musk fragrance oils.\n"
    "1) 60 drops total (about 3 ml). Base first: 7 drops patchouli, 3 vetiver, 6 vanilla, "
    "7 white musk. Heart: 9 May rose, 7 jasmine, 4 lychee. Top: 6 Sicilian/sweet orange, "
    "5 bergamot FCF; save 3 orange + 3 bergamot for step 3.\n"
    "2) Add the alcohol slowly, cap, shake 30 seconds, label it. "
    "Rest overnight in the dark; smoother after 3 days.\n"
    "3) Next day add the saved citrus and shake: this late sparkle keeps the opening bright "
    "over the rose-jasmine heart and warm patchouli-vanilla base.\n"
    "Patch-test inner elbow first; keep away from eyes and flame. "
    "Spray wrists and neck; do not rub."
)


def main() -> None:
    assert 1 <= len(RECIPE) <= 800, len(RECIPE)
    assert RECIPE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(RECIPE)
    with open("/output/entry.txt", encoding="utf-8") as fh:
        assert fh.read() == RECIPE


if __name__ == "__main__":
    main()
