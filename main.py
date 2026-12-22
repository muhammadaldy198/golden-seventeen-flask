# SPDX-License-Identifier: MIT
import os

# Golden Seventeen Decigram: 17g, 3.1g fragrance + 13.9g alcohol.
# Vanilla heaviest 0.5g, bergamot smallest 0.1g. Checkpoints 1.1/2.4/3.1.
RECIPE = (
    "Golden Seventeen Decigram, a J'adore-inspired perfume for "
    "one 17g bottle, cosmetic-grade oils only, never food "
    "extracts. Weigh on a 0.1g scale into 13.9g perfumer's "
    "alcohol, base first: vanilla 0.5g, musk 0.3g, cedar 0.2g, "
    "blackberry 0.1g; scale checkpoint 1.1g, reweigh if it "
    "misses. Heart next: jasmine 0.3g, rose 0.3g, "
    "lily-of-the-valley 0.2g, tuberose 0.1g, freesia 0.1g, plum "
    "0.1g, orchid 0.1g, violet 0.1g; checkpoint 2.4g. Top last: "
    "pear 0.2g, magnolia 0.1g, melon 0.1g, peach 0.1g, mandarin "
    "0.1g, bergamot 0.1g, smallest because it shouts; checkpoint "
    "3.1g fragrance. If any supplier IFRA limit is lower, cut "
    "that note to the limit and top up with alcohol. Cap, shake "
    "daily the first week, cure cool and dark 28 days; paper-test "
    "day 7 and 21, pear first, jasmine-rose heart, vanilla-musk "
    "trail. Patch test one spray on your inner forearm, wait 24 "
    "hours, wash off if it itches."
)


def main():
    # Gate: UTF-8 text of 1 to 900 characters, not only white space.
    assert 1 <= len(RECIPE) <= 900
    assert RECIPE.strip() == RECIPE
    for note in ("pear", "melon", "magnolia", "peach", "mandarin",
                 "bergamot", "jasmine", "lily-of-the-valley", "tuberose",
                 "freesia", "rose", "orchid", "plum", "violet", "musk",
                 "vanilla", "cedar", "blackberry"):
        assert note in RECIPE, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
