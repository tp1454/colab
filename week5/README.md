# Week 5 KNN Exercises

Two classification tasks using k-Nearest Neighbors (KNN):

1. Iris dataset (toy example) — choose optimal K and weights, evaluate performance.
2. Letter Recognition dataset — tune K on larger multiclass problem, evaluate per-letter performance.

## Directory Layout

```
week5/
  data/                # Provided datasets (iris, letter-recognition)
  code/                # Scripts & notebooks
  result/              # Generated artifacts
    model/             # Saved models & scalers (.joblib)
    metrics/           # Evaluation metrics (.csv / .json)
    cv/                # Cross-validation results per K
    pic/               # Plots (accuracy curves, confusion matrices, PCA)
    processed/         # Optional cached splits / transformed arrays
```

## Installation

Activate your virtual environment then install requirements:

```
python -m pip install -r week5/requirements.txt
```

## Scripts

### Iris

```
python week5/code/knn_iris.py --data-path week5/data/iris/iris.data \
  --k-grid 1 3 5 7 9 11 13 15 17 19 21 23 25 27 29 31 \
  --weights uniform distance --test-size 0.2 --metric accuracy
```

### Letter Recognition

```
python week5/code/knn_letter.py --data-path week5/data/letter+recognition/letter-recognition.data \
  --k-grid 1 3 5 7 9 11 15 21 31 41 \
  --weights uniform distance --test-size 0.2 --metric accuracy
```

Use `--score f1_macro` to switch scoring. Add `--save-pca` for Iris PCA plot.

## Outputs

- Models: `result/model/*_knn.joblib`
- Scalers: `result/model/*_scaler.joblib`
- CV table: `result/cv/{iris|letter}_knn_cv.csv`
- Metrics: `result/metrics/{iris|letter}_knn_test_metrics.csv`
- Plots: accuracy vs K, confusion matrix, optional PCA scatter.

## Reproducibility

- Fixed `random_state=42` for splits.
- All paths relative to repository root.
- Record environment info in metadata JSON (planned).

## Next

Implement notebooks (`knn_iris.ipynb`, `knn_letter.ipynb`) for exploratory analysis and narrative.
