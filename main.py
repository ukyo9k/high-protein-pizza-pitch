"""Pitch the 1 kg High-Protein Pizza.

Writes one short pitch for the 1 kg high-protein pizza recipe to
/output/entry.txt. Stdlib only, deterministic.

The pitch names the ingredients and amounts that carry a whole kilo of
pizza to about 120g of protein: 250g fat-free Greek yogurt (~25g protein)
and 200g self-raising flour (~20g) in the crust, 120g reduced-fat
mozzarella (~30g) and 150g chicken breast (~46g) on top, plus 120g tomato
passata. The gate requires 1-600 characters of non-whitespace UTF-8 text,
which validate() checks before the file is written.
"""


def validate(text: str) -> None:
    """Check the pitch meets the competition gate: 1-600 chars, not blank."""
    if not (1 <= len(text) <= 600):
        raise ValueError(f"pitch is {len(text)} characters, must be 1-600")
    if not text.strip():
        raise ValueError("pitch must not be only whitespace")
    text.encode("utf-8")  # raises if not valid UTF-8-encodable text

import os

PITCH = (
    "One kilo of pizza that actually hits your macros. Knead 250g fat-free "
    "Greek yogurt with 200g self-raising flour \u2014 no yeast, no waiting, "
    "rolled out in five minutes. Spread 120g tomato passata, then 120g "
    "reduced-fat mozzarella, 150g sliced chicken breast, peppers and red "
    "onion. Twenty minutes at 220\u00b0C and it lands golden, blistered and "
    "properly cheesy: about 120g of protein in the whole kilo, with the "
    "chicken and mozzarella doing most of the work. It eats like a "
    "Friday-night takeaway, not a diet compromise \u2014 one bowl, "
    "shop-bought ingredients, baked tonight."
)


def main() -> None:
    validate(PITCH)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
