# Business intelligence platform (module 3)

Exploratory analysis and data preparation before a model is trained.

## Technical details

42 Abu Dhabi, Data Science Piscine, module 3: data analysis on the knight dataset (Jedi or Sith).

| Exercise | File | What it does |
|---|---|---|
| ex00 | `Histogram.py` | Histograms of each skill |
| ex01 | `Correlation.py` | Correlation of each skill with the target |
| ex02 | `points.py` | Scatter plots that separate the classes and plots that do not |
| ex03 | `standardization.py` | Standardize the data |
| ex04 | `Normalization.py` | Normalize the data |
| ex05 | `split.py` | Split `Train_knight.csv` into training and validation sets |

Stack: Python, pandas, matplotlib, seaborn, scikit-learn.

```sh
uv sync
uv run python ex00/Histogram.py
```

The CSV files come from the subject and are not in this repo.
