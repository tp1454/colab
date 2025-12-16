"""KNN experiment for Letter Recognition dataset.
Uses shared utilities with a tuned K grid suitable for larger dataset.
"""
from pathlib import Path
import json
from utils_knn import run_knn

def main():
    data_path = "week5/data/letter+recognition/letter-recognition.data"  # relative path
    k_grid = [1,3,5,7,9,11,15,21,31,41]
    weights = ["uniform", "distance"]
    result_root = Path("week5/result")
    report = run_knn(
        data_path=data_path,
        dataset_type="letter",
        k_grid=k_grid,
        weights=weights,
        test_size=0.2,
        scoring="accuracy",
        result_root=result_root,
    )
    print(json.dumps(report, indent=2))

if __name__ == "__main__":
    main()
