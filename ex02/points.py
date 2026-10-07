"""Exercise 02: scatter plots that separate, and scatter plots that mix.

Two pairs of skills are drawn for each file.

* Empowered against Stims. Both track the target closely, around 0.79
  and 0.79 in exercise 01, so the two sides fall into two clusters.
* Push against Deflection. Neither tracks the target, around 0.02 and
  0.03, so the two sides land on top of each other.

Four plots in all: the separating pair and the mixing pair, once for
Train_knight.csv with a colour per side, once for Test_knight.csv where
no side is known.

    uv run python ex02/points.py [train_csv] [test_csv]
"""

import os
import sys

import matplotlib.pyplot as plt
import pandas as pd

SEPARATING = ("Empowered", "Stims")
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


def scatter(axis, data: pd.DataFrame, pair: tuple[str, str],
            title: str) -> None:
    """Draw one pair of skills, coloured by side when the side is known."""
    x_name, y_name = pair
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


def plot_file(data: pd.DataFrame, label: str) -> None:
    """Draw the separating pair and the mixing pair for one file."""
    figure, axes = plt.subplots(1, 2, figsize=(12, 5))
    figure.suptitle(label)
    scatter(axes[0], data, SEPARATING, "separated clusters")
    scatter(axes[1], data, MIXING, "mixed clusters")
    figure.tight_layout()


def main() -> None:
    """Draw the four plots the subject asks for."""
    try:
        train_path = sys.argv[1] if len(sys.argv) > 1 else find_csv(
            "Train_knight.csv")
        test_path = sys.argv[2] if len(sys.argv) > 2 else find_csv(
            "Test_knight.csv")
        train = pd.read_csv(train_path)
        test = pd.read_csv(test_path)
        for pair in (SEPARATING, MIXING):
            for name in pair:
                if name not in train.columns or name not in test.columns:
                    raise ValueError(f"no column named {name}")
    except (OSError, ValueError, pd.errors.ParserError) as error:
        print(f"error: {error}", file=sys.stderr)
        return

    plot_file(train, "Train_knight.csv")
    plot_file(test, "Test_knight.csv")
    plt.show()


if __name__ == "__main__":
    main()
