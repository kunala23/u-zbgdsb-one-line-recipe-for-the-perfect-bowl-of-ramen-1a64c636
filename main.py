"""One-line recipe for the perfect bowl of ramen (make.fun entry).

Draft angle: a weeknight bowl someone can actually cook tonight,
with the memorable trick saved for the end of the sentence.
Broth, timing, seasoning and toppings all have to fit one line.
Butter at the end is the trick: it rounds the chilli heat.
"""

import os

ENTRY = (
    "Simmer 1L water 10 minutes with ginger, garlic, miso, soy and sesame oil, "
    "cook ramen noodles 3 minutes in it, top with a 6-minute egg, "
    "scallion and chilli crisp, and finish with a knob of butter."
)


def main() -> None:
    # Grader reads /output/entry.txt; the env var only redirects tests.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
