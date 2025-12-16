import argparse
from pathlib import Path
from typing import List, Tuple
import json
import joblib
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.metrics import accuracy_score, f1_score, confusion_matrix, classification_report
from sklearn.neighbors import KNeighborsClassifier

RANDOM_STATE = 42

# -------------------- Data Loading -------------------- #

def load_iris_csv(path: str) -> Tuple[pd.DataFrame, pd.Series]:
    df = pd.read_csv(path, header=None)
    df = df.dropna()
    df.columns = ["sepal_length", "sepal_width", "petal_length", "petal_width", "species"]
    X = df.drop("species", axis=1)
    y = df["species"]
    return X, y

def load_letter_csv(path: str) -> Tuple[pd.DataFrame, pd.Series]:
    df = pd.read_csv(path, header=None)
    df = df.dropna()
    # first column letter, rest 16 features
    feature_cols = [f"f{i}" for i in range(1, 17)]
    df.columns = ["letter"] + feature_cols
    X = df[feature_cols]
    y = df["letter"]
    return X, y

# -------------------- Preprocessing -------------------- #

def scale_features(X_train: pd.DataFrame, X_test: pd.DataFrame) -> Tuple[np.ndarray, np.ndarray, StandardScaler]:
    scaler = StandardScaler()
    X_train_s = scaler.fit_transform(X_train)
    X_test_s = scaler.transform(X_test)
    return X_train_s, X_test_s, scaler

# -------------------- CV & Training -------------------- #

def evaluate_k_grid(X: np.ndarray, y: np.ndarray, k_values: List[int], weights: List[str], scoring: str = "accuracy", n_splits: int = 5) -> pd.DataFrame:
    records = []
    skf = StratifiedKFold(n_splits=n_splits, shuffle=True, random_state=RANDOM_STATE)
    for w in weights:
        for k in k_values:
            model = KNeighborsClassifier(n_neighbors=k, weights=w)
            scores = cross_val_score(model, X, y, cv=skf, scoring=scoring, n_jobs=-1)
            records.append({"k": k, "weights": w, "scoring": scoring, "mean_score": scores.mean(), "std_score": scores.std(), "fold_scores": scores})
    return pd.DataFrame(records)

# -------------------- Plotting -------------------- #

def plot_accuracy_curve(cv_df: pd.DataFrame, out_path: Path):
    plt.figure(figsize=(8,5))
    sns.lineplot(data=cv_df, x="k", y="mean_score", hue="weights", marker="o")
    plt.xlabel("K")
    plt.ylabel("Mean CV Score")
    plt.title("KNN Cross-Validation Performance")
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(out_path)
    plt.close()


def plot_confusion_matrix(cm: np.ndarray, labels: List[str], out_path: Path):
    plt.figure(figsize=(6,5))
    sns.heatmap(cm, annot=False, cmap="Blues", xticklabels=labels, yticklabels=labels)
    plt.xlabel("Predicted")
    plt.ylabel("True")
    plt.title("Confusion Matrix")
    plt.tight_layout()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(out_path)
    plt.close()

# -------------------- Persistence -------------------- #

def save_joblib(obj, path: Path):
    path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(obj, path)


def save_metrics_report(report: dict, path: Path):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)

# -------------------- Utility -------------------- #

def select_best(cv_df: pd.DataFrame) -> pd.Series:
    return cv_df.sort_values("mean_score", ascending=False).iloc[0]

# -------------------- Main Execution Helpers -------------------- #

def run_knn(data_path: str, dataset_type: str, k_grid: List[int], weights: List[str], test_size: float, scoring: str, result_root: Path):
    from sklearn.model_selection import train_test_split

    if dataset_type == "iris":
        X, y = load_iris_csv(data_path)
    elif dataset_type == "letter":
        X, y = load_letter_csv(data_path)
    else:
        raise ValueError("dataset_type must be 'iris' or 'letter'")

    label_encoder = LabelEncoder()
    y_enc = label_encoder.fit_transform(y)

    X_train, X_test, y_train, y_test = train_test_split(X, y_enc, test_size=test_size, stratify=y_enc, random_state=RANDOM_STATE)

    X_train_s, X_test_s, scaler = scale_features(X_train, X_test)

    cv_df = evaluate_k_grid(X_train_s, y_train, k_grid, weights, scoring=scoring)

    best = select_best(cv_df)
    best_model = KNeighborsClassifier(n_neighbors=int(best.k), weights=best.weights)
    best_model.fit(X_train_s, y_train)

    y_pred = best_model.predict(X_test_s)

    acc = accuracy_score(y_test, y_pred)
    f1_macro = f1_score(y_test, y_pred, average="macro")
    cm = confusion_matrix(y_test, y_pred)
    class_report = classification_report(y_test, y_pred, target_names=label_encoder.classes_, output_dict=True)

    # Paths
    cv_path = result_root / "cv" / f"{dataset_type}_knn_cv.csv"
    plot_path = result_root / "pic" / f"{dataset_type}_knn_accuracy_vs_k.png"
    cm_plot_path = result_root / "pic" / f"{dataset_type}_knn_confusion_matrix.png"
    model_path = result_root / "model" / f"{dataset_type}_knn.joblib"
    scaler_path = result_root / "model" / f"{dataset_type}_scaler.joblib"
    le_path = result_root / "model" / f"{dataset_type}_label_encoder.joblib"
    metrics_json_path = result_root / "metrics" / f"{dataset_type}_knn_test_metrics.json"

    cv_df.to_csv(cv_path, index=False)
    plot_accuracy_curve(cv_df, plot_path)
    plot_confusion_matrix(cm, list(label_encoder.classes_), cm_plot_path)

    save_joblib(best_model, model_path)
    save_joblib(scaler, scaler_path)
    save_joblib(label_encoder, le_path)

    metrics_report = {
        "dataset": dataset_type,
        "best_params": {"k": int(best.k), "weights": best.weights},
        "cv_best_mean_score": float(best.mean_score),
        "test_accuracy": float(acc),
        "test_f1_macro": float(f1_macro),
        "scoring": scoring,
        "n_samples_train": int(X_train.shape[0]),
        "n_samples_test": int(X_test.shape[0]),
        "classification_report": class_report,
    }
    save_metrics_report(metrics_report, metrics_json_path)

    return metrics_report

# -------------------- CLI -------------------- #

def parse_args():
    parser = argparse.ArgumentParser(description="Run KNN experiments for Iris or Letter dataset.")
    parser.add_argument("--data-path", required=True, help="Path to dataset CSV file")
    parser.add_argument("--dataset", choices=["iris", "letter"], required=True, help="Dataset type")
    parser.add_argument("--k-grid", nargs="+", type=int, default=[1,3,5,7,9,11,13,15,17,19,21,23,25,27,29,31], help="List of K values")
    parser.add_argument("--weights", nargs="+", default=["uniform", "distance"], help="Weights options")
    parser.add_argument("--test-size", type=float, default=0.2, help="Test size proportion")
    parser.add_argument("--scoring", type=str, default="accuracy", help="Scoring metric for CV")
    parser.add_argument("--result-root", type=str, default="week5/result", help="Root directory for outputs")
    return parser.parse_args()


def main_cli():
    args = parse_args()
    result_root = Path(args.result_root)
    report = run_knn(
        data_path=args.data_path,
        dataset_type=args.dataset,
        k_grid=args.k_grid,
        weights=args.weights,
        test_size=args.test_size,
        scoring=args.scoring,
        result_root=result_root,
    )
    print(json.dumps(report, indent=2))

if __name__ == "__main__":
    main_cli()
