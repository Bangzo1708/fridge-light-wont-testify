"""Your Fridge Light Saw Everything at 3 A.M. — one line, <=160 chars.

Three candidate variants, three different angles:

A. Impossible-blame angle:
   "I lit her eating the last Thanksgiving turkey leg at 3 a.m., mumbling
   'tryptophan, for sleep'; breakfast will blame Uncle Ray, vegan since 2016."
   Clean structure and a specific excuse, but the "blame someone who
   obviously couldn't have" turn is the most obvious move in this brief,
   so a field of thousands will be full of cousins of it.

B. Visual-prop angle:
   "I saw Mom finish the leftover mint-chip pint at 3 a.m. with a soup ladle,
   mumbling 'freezer burn'; breakfast will blame Dad, who hates mint."
   The ladle is a memorable first-glance image and the excuse is hearable,
   but the closing turn is the same impossible-blame shape as A.

C. Accomplice-light angle (CHOSEN):
   "I lit him eating his sister's leftover dumplings at 3 a.m., muttering
   'she said I could'; breakfast blames her boyfriend. I won't testify:
   he changed my bulb."
   (Revised after first run: "muttering" is the mid-bite register the brief
   asks for, and one changes a bulb rather than fixes it.)
   Chosen because every required beat is concrete and hearable — a named
   leftover with an owner, a false-permission excuse mumbled mid-bite, a
   specific person blamed at breakfast — and the final clause turns on the
   one thing only this narrator can say: the light watched all night and
   is choosing silence out of a debt. That reframes the watching itself,
   which is the brief's fifth criterion, instead of repeating the
   impossible-blame twist the rest of the field will lean on.
"""

import os

LINE = (
    "I lit him eating his sister's leftover dumplings at 3 a.m., "
    "muttering 'she said I could'; breakfast blames her boyfriend. "
    "I won't testify: he changed my bulb."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except FileNotFoundError:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
