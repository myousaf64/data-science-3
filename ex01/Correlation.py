"""Exercise 01: how strongly each skill tracks the side of the force.

The target is a label, so it becomes a number first: Jedi is 1 and Sith
is 0. The Pearson coefficient is then read between the target and every
skill, and the list is sorted by strength.

The absolute value is what ranks the skills: a coefficient of -0.8 ties
a skill to the target exactly as tightly as +0.8 does, it only points
the other way.

    uv run python ex01/Correlation.py [train_csv]
"""

import os
import sys

import pandas as pd

TARGET = "knight"


def find_csv(name: str) -> str:
    """Return the path of a data file, searched in the usual places."""
    folders = (".", "resources", "..", "../resources", "../..")
    for folder in folders:
        path = os.path.join(folder, name)
        if os.path.isfile(path):
            return path
    raise FileNotFoundError(f"cannot find {name}")


def correlation_with_target(data: pd.DataFrame) -> pd.Series:
    """Return every skill ranked by how strongly it tracks the target."""
    numeric = data.copy()
    numeric[TARGET] = (numeric[TARGET] == "Jedi").astype(int)
    coefficients = numeric.corr()[TARGET].abs()
    return coefficients.sort_values(ascending=False)


def main() -> None:
    """Print the ranking of the skills."""
    try:
        path = sys.argv[1] if len(sys.argv) > 1 else find_csv(
            "Train_knight.csv")
        data = pd.read_csv(path)
        if TARGET not in data.columns:
            raise ValueError(f"{path} has no {TARGET} column")
        ranking = correlation_with_target(data)
    except (OSError, ValueError, pd.errors.ParserError) as error:
        print(f"error: {error}", file=sys.stderr)
        return
    for name, value in ranking.items():
        print(f"{name:<15}{value:.6f}")


if __name__ == "__main__":
    main()
