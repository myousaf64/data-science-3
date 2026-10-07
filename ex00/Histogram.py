"""Exercise 00: histograms of the knight data.

The first figure shows every skill of Test_knight.csv on its own axes.
The second shows the same skills for Train_knight.csv, split by the
target column, so the separation between Jedi and Sith becomes visible
skill by skill.

    uv run python ex00/Histogram.py [train_csv] [test_csv]
"""

import os
import sys

import matplotlib.pyplot as plt
import pandas as pd

# The two sides of the force, and the colour each one gets.
SIDES = {"Jedi": "tab:blue", "Sith": "tab:red"}


def find_csv(name: str) -> str:
    """Return the path of a data file, searched in the usual places."""
    folders = (".", "resources", "..", "../resources", "../..")
    for folder in folders:
        path = os.path.join(folder, name)
        if os.path.isfile(path):
            return path
    raise FileNotFoundError(f"cannot find {name}")


def grid_shape(count: int) -> tuple[int, int]:
    """Return the number of rows and columns for `count` subplots."""
    columns = 6
    rows = (count + columns - 1) // columns
    return rows, columns


def plot_all_skills(data: pd.DataFrame, title: str) -> None:
    """Draw one histogram per skill, all on the same figure."""
    skills = [name for name in data.columns if name != "knight"]
    rows, columns = grid_shape(len(skills))
    figure, axes = plt.subplots(rows, columns, figsize=(18, 10))
    figure.suptitle(title)
    flat = axes.flatten()
    for axis, skill in zip(flat, skills):
        axis.hist(data[skill], bins=42, color="tab:green")
        axis.set_title(skill, fontsize=9)
        axis.tick_params(labelsize=7)
    for axis in flat[len(skills):]:
        axis.set_visible(False)
    figure.tight_layout()


def plot_skills_by_side(data: pd.DataFrame, title: str) -> None:
    """Draw one histogram per skill, with one colour per side."""
    skills = [name for name in data.columns if name != "knight"]
    rows, columns = grid_shape(len(skills))
    figure, axes = plt.subplots(rows, columns, figsize=(18, 10))
    figure.suptitle(title)
    flat = axes.flatten()
    for axis, skill in zip(flat, skills):
        for side, colour in SIDES.items():
            axis.hist(
                data.loc[data["knight"] == side, skill],
                bins=42,
                alpha=0.5,
                color=colour,
                label=side,
            )
        axis.set_title(skill, fontsize=9)
        axis.tick_params(labelsize=7)
    for axis in flat[len(skills):]:
        axis.set_visible(False)
    flat[0].legend(fontsize=8)
    figure.tight_layout()


def main() -> None:
    """Draw the two figures the subject asks for."""
    try:
        train_path = sys.argv[1] if len(sys.argv) > 1 else find_csv(
            "Train_knight.csv")
        test_path = sys.argv[2] if len(sys.argv) > 2 else find_csv(
            "Test_knight.csv")
        test = pd.read_csv(test_path)
        train = pd.read_csv(train_path)
        if "knight" not in train.columns:
            raise ValueError(f"{train_path} has no knight column")
    except (OSError, ValueError, pd.errors.ParserError) as error:
        print(f"error: {error}", file=sys.stderr)
        return

    plot_all_skills(test, "Test_knight.csv: every skill, no target known")
    plot_skills_by_side(train, "Train_knight.csv: every skill, Jedi vs Sith")
    plt.show()


if __name__ == "__main__":
    main()
