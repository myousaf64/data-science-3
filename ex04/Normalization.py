"""Exercise 04: normalize the knight data.

Normalizing rescales every skill into the range 0 to 1:

    n = (value - minimum) / (maximum - minimum)

Standardizing, in exercise 03, centres the data and keeps the spread.
Normalizing instead pins the smallest value to 0 and the largest to 1,
which is what a model wants when it needs a bounded input rather than
a centred one. The price is sensitivity: one extreme value stretches
the range and squeezes everything else together.

The program prints the raw table, then the normalized one, and draws
the mixing plot of exercise 02, the one standardization did not show.

    uv run python ex04/Normalization.py [csv ...]
"""

import os
import sys

import matplotlib.pyplot as plt
import pandas as pd

MIXING = ("Push", "Deflection")
SIDES = {"Jedi": "tab:blue", "Sith": "tab:red"}


def find_csv(name: str) -> str:
    """Return the path of a data file, searched in the usual places."""
    folders = (".", "resources", "..", "../resources", "../..")
    for folder in folders:
        path = os.path.join(folder, name)
        if os.path.isfile(path):
            return path
    raise FileNotFoundError(f"cannot find {name}")


def normalize(data: pd.DataFrame) -> pd.DataFrame:
    """Return the skills rescaled into the range 0 to 1."""
    skills = data.drop(columns=["knight"], errors="ignore")
    spread = skills.max() - skills.min()
    # A skill with one single value has no spread. Leave it at zero
    # instead of dividing by zero.
    spread = spread.replace(0, 1)
    scaled = (skills - skills.min()) / spread
    if "knight" in data.columns:
        scaled["knight"] = data["knight"]
    return scaled


def scatter(axis, data: pd.DataFrame, title: str) -> None:
    """Draw the mixing pair, coloured by side when it is known."""
    x_name, y_name = MIXING
    if "knight" in data.columns:
        for side, colour in SIDES.items():
            rows = data[data["knight"] == side]
            axis.scatter(rows[x_name], rows[y_name], s=12, alpha=0.6,
                         color=colour, label=side)
        axis.legend(fontsize=8)
    else:
        axis.scatter(data[x_name], data[y_name], s=12, alpha=0.6,
                     color="tab:green")
    axis.set_xlabel(x_name)
    axis.set_ylabel(y_name)
    axis.set_title(title, fontsize=10)


def main() -> None:
    """Print and draw the normalized version of every given file."""
    names = sys.argv[1:] or ["Train_knight.csv", "Test_knight.csv"]
    try:
        paths = [name if os.path.isfile(name) else find_csv(name)
                 for name in names]
        tables = [pd.read_csv(path) for path in paths]
    except (OSError, ValueError, pd.errors.ParserError) as error:
        print(f"error: {error}", file=sys.stderr)
        return

    figure, axes = plt.subplots(1, len(tables), figsize=(6 * len(tables), 5),
                                squeeze=False)
    figure.suptitle("normalized data, the mixing pair")
    for axis, path, table in zip(axes[0], paths, tables):
        scaled = normalize(table)
        print(f"=== {os.path.basename(path)}: raw")
        print(table.drop(columns=["knight"], errors="ignore"))
        print(f"=== {os.path.basename(path)}: normalized")
        print(scaled.drop(columns=["knight"], errors="ignore"))
        print()
        scatter(axis, scaled, os.path.basename(path))
    figure.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
