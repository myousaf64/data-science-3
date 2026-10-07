"""Exercise 05: split Train_knight.csv into a training and a validation set.

The split keeps 80 percent for training and 20 percent for validation.

Why 80/20. The file holds 398 knights, which is small. The training
side has to stay big enough for a model to learn 30 skills, and 318
rows is already thin for that. The validation side only has to say
whether the model generalises, and 80 rows measure an f1-score to
about one point, which is enough to compare models. Moving to 70/30
would buy little precision on the score and cost real learning; moving
to 90/10 would leave 40 validation rows, where a handful of mistakes
swings the score by several points.

The draw is stratified: each side of the force keeps its share of the
file in both halves. Without that, a random draw on a 62/38 split can
hand the validation set a very different balance and make the score
say more about the draw than about the model.

    uv run python ex05/split.py Train_knight.csv [ratio] [seed]
"""

import os
import sys

import pandas as pd

TARGET = "knight"
DEFAULT_RATIO = 0.8
DEFAULT_SEED = 42
TRAINING_FILE = "Training_knight.csv"
VALIDATION_FILE = "Validation_knight.csv"


def find_csv(name: str) -> str:
    """Return the path of a data file, searched in the usual places."""
    folders = (".", "resources", "..", "../resources", "../..")
    for folder in folders:
        path = os.path.join(folder, name)
        if os.path.isfile(path):
            return path
    raise FileNotFoundError(f"cannot find {name}")


def stratified_split(data: pd.DataFrame, ratio: float,
                     seed: int) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Return a training part and a validation part of the given data.

    Each side of the force keeps its share of the file in both parts.
    """
    training_parts = []
    validation_parts = []
    for _, group in data.groupby(TARGET, sort=True):
        shuffled = group.sample(frac=1.0, random_state=seed)
        cut = round(len(shuffled) * ratio)
        training_parts.append(shuffled.iloc[:cut])
        validation_parts.append(shuffled.iloc[cut:])
    training = pd.concat(training_parts).sample(frac=1.0, random_state=seed)
    validation = pd.concat(validation_parts).sample(frac=1.0,
                                                    random_state=seed)
    return training, validation


def main() -> None:
    """Write the two files and report what went into each one."""
    try:
        name = sys.argv[1] if len(sys.argv) > 1 else "Train_knight.csv"
        ratio = float(sys.argv[2]) if len(sys.argv) > 2 else DEFAULT_RATIO
        seed = int(sys.argv[3]) if len(sys.argv) > 3 else DEFAULT_SEED
        if not 0.0 < ratio < 1.0:
            raise ValueError("the ratio must sit between 0 and 1")
        path = name if os.path.isfile(name) else find_csv(name)
        data = pd.read_csv(path)
        if TARGET not in data.columns:
            raise ValueError(f"{path} has no {TARGET} column")
        training, validation = stratified_split(data, ratio, seed)
        training.to_csv(TRAINING_FILE, index=False)
        validation.to_csv(VALIDATION_FILE, index=False)
    except (OSError, ValueError, pd.errors.ParserError) as error:
        print(f"error: {error}", file=sys.stderr)
        return

    total = len(data)
    print(f"{path}: {total} knights")
    for label, part in ((TRAINING_FILE, training),
                        (VALIDATION_FILE, validation)):
        share = 100 * len(part) / total
        counts = part[TARGET].value_counts().to_dict()
        print(f"{label}: {len(part)} rows ({share:.1f}%) {counts}")


if __name__ == "__main__":
    main()
