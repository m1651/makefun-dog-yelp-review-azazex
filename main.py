"""Write this dog's one-line Yelp review of living with its owner."""

import os

REVIEW = (
    "★★★☆☆ Maya vacuums around me like furniture, apologizes to the "
    "Roomba she bumped — never to me. Sundays: warm laundry dumped on "
    "the couch, me nesting, her pretending not to see. Will return."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    """Write the review to the output file, creating its directory."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
