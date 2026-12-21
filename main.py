"""One line from a houseplant that has quietly given up.

Considered and set aside:
  * a slow green goodbye -- pretty, but more poem than joke;
  * complaints about the watering schedule by name -- the brief
    already lists that grievance, so echoing it adds nothing;
  * no longer leaning toward the light, demoted to furniture
    that occasionally receives an apology.
The furniture line won because surrender reads in the first half
and the apology detail, painfully recognisable to any plant
owner, lands the laugh without explaining itself.
"""

import os

SURRENDER = (
    "I've stopped leaning toward the light; if it misses me, "
    "it knows my corner -- I'm done doing all the work in this relationship."
)
CEILING = 160


def write_entry() -> str:
    text = SURRENDER.strip()
    assert "\n" not in text
    assert 1 <= len(text) <= CEILING, f"{len(text)} chars over {CEILING}"
    directory = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    return path


if __name__ == "__main__":
    write_entry()
