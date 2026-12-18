"""Cold brew concentrate recipe: writes entry.txt, no trailing newline.

Ratio audit for the recipe below:
- Steep: 75g coffee in 600g water is a 1:8 concentrate.
- Serve: 100g concentrate plus 100g water is a 1:1 dilution.
- Cup: the two steps together land near 1:16, a balanced strength.
- Fridge steeping at 4C for 24h keeps extraction clean and sweet.
- Never squeezing the grounds keeps bitter fines out of the cup.
"""

import os

ENTRY = (
    "75g medium-roast coffee, coarse as sea salt; 600g filtered water "
    "(1:8) in jar, stir 10s, steep 24h at 4C. Paper-filter; never squeeze "
    "out bitter fines. Serve 100g+100g water (1:1)."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(os.path.join(env_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    written = 0
    last_error = None
    for path in dict.fromkeys(targets):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="") as f:
                f.write(ENTRY)
            written += 1
        except OSError as exc:
            last_error = exc
    if written == 0 and last_error is not None:
        raise last_error


if __name__ == "__main__":
    main()
