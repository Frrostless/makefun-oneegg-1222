"""One-egg entry: a single sentence about cooking one egg.

When executed, this module saves the sentence in ``TEXT`` as
``entry.txt``.  It looks for the output folder in the environment
variable ``MAKEFUN_OUTPUT_DIR`` and uses ``/output`` when that
variable is unset, matching what the make.fun runner provides.

Revisions only replace the ``TEXT`` constant.  Everything else --
the sanity check on its length, the folder handling, and the
final print -- is shared boilerplate that should not need to
change between one version of the sentence and the next.
"""

import os
import sys
from pathlib import Path


# The sentence for this version, written to entry.txt verbatim.
TEXT = 'Soft-scramble one egg with a teaspoon of miso butter until just glossy, then spoon it over toast with black pepper — savory, silky, and far richer than one egg should taste.'


# One sentence needs only loose bounds.  They exist to fail loudly
# if the constant is ever emptied or pasted twice by accident.
MIN_LENGTH = 40
MAX_LENGTH = 1000


def sanity_check(text):
    """Raise ValueError unless *text* looks like a finished entry."""
    if not isinstance(text, str):
        raise ValueError("the entry must be a string")
    if text != text.strip():
        raise ValueError("the entry has leading or trailing space")
    if len(text) < MIN_LENGTH:
        raise ValueError("the entry is too short to be a sentence")
    if len(text) > MAX_LENGTH:
        raise ValueError("the entry runs past this field's limit")
    return text


def output_folder():
    """Return the folder that should receive ``entry.txt``."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return Path(configured)
    return Path("/output")


def emit(text, folder):
    """Write *text* into *folder*, creating the folder first."""
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(text, encoding="utf-8")
    return target


def main():
    """Validate, write, and echo the entry; 0 means success."""
    try:
        sentence = sanity_check(TEXT)
    except ValueError as error:
        print(f"bad entry: {error}", file=sys.stderr)
        return 1
    emit(sentence, output_folder())
    print(sentence)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
