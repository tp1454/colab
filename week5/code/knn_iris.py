"""KNN experiment for Iris dataset.
Wraps shared utilities with a simpler interface and default grid.
"""
from pathlib import Path
import json
from utils_knn import run_knn

def main():
    data_path = "week5/data/iris/iris.data"  # relative path
    k_grid = [1,3,5,7,9,11,13,15,17,19,21,23,25,27,29,31]
    weights = ["uniform", "distance"]
    result_root = Path("week5/result")
    report = run_knn(
        data_path=data_path,
        dataset_type="iris",
        k_grid=k_grid,
        weights=weights,
        test_size=0.2,
        scoring="accuracy",
        result_root=result_root,
    )
    print(json.dumps(report, indent=2))

if __name__ == "__main__":
    main()
