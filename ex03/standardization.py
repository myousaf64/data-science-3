"""Exercise 03: standardize the knight data.

Standardizing moves every skill to a mean of 0 and a standard
deviation of 1:

    z = (value - mean) / standard deviation

The skills arrive on wildly different scales, from Midi-chlorien near
0.06 to Sprint in the thousands. A model that measures distance would
hear only the loudest column. Standardizing gives every skill the same
voice, and it keeps the shape of each distribution, outliers included.

The program prints the raw table, then the standardized one, and draws
the separating plot of exercise 02 on the standardized data.

    uv run python ex03/standardization.py [csv ...]
"""

import os
import sys

import matplotlib.pyplot as plt
import pandas as pd

SEPARATING = ("Empowered", "Stims")
SIDES = {"Jedi": "tab:blue", "Sith": "tab:red"}


def find_csv(name: str) -> str:
    """Return the path of a data file, searched in the usual places."""
    folders = (".", "resources", "..", "../resources", "../..")
    for folder in folders:
        path = os.path.join(folder, name)
        if os.path.isfile(path):
            return path
    raise FileNotFoundError(f"cannot find {name}")


def standardize(data: pd.DataFrame) -> pd.DataFrame:
    """Return the skills centred on 0 with a standard deviation of 1."""
    skills = data.drop(columns=["knight"], errors="ignore")
    scaled = (skills - skills.mean()) / skills.std()
    if "knight" in data.columns:
        scaled["knight"] = data["knight"]
    return scaled


def scatter(axis, data: pd.DataFrame, title: str) -> None:
    """Draw the separating pair, coloured by side when it is known."""
    x_name, y_name = SEPARATING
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
    """Print and draw the standardized version of every given file."""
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
    figure.suptitle("standardized data, the separating pair")
    for axis, path, table in zip(axes[0], paths, tables):
        scaled = standardize(table)
        print(f"=== {os.path.basename(path)}: raw")
        print(table.drop(columns=["knight"], errors="ignore"))
        print(f"=== {os.path.basename(path)}: standardized")
        print(scaled.drop(columns=["knight"], errors="ignore"))
        print()
        scatter(axis, scaled, os.path.basename(path))
    figure.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
