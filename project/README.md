# Melting Point prediction(RDKit)

Summary

- **Purpose:** Extract molecular descriptors from SMILES using `RDKit`, analyze which features affect melting point, and train a baseline LightGBM model to predict melting point (`Tm`).
- **Primary flow:** feature extraction (3D and 2D descriptors) → exploratory data analysis (EDA) → baseline model training and evaluation.

Project layout (relevant files)

- `main-data/` : raw source CSVs (e.g., `train.csv`, PubChem cache).
- `preprocessing.ipynb` : feature extraction pipeline using `RDKit`. Produces `result/data/melting_point_features.csv` and `melting_point_features.parquet` when run.
- `eda.ipynb` : EDA.
- `data` : output artifacts (examples in repo):
  - `melting_point_features.csv` : extracted features + `Tm` target.

Dependencies & environment notes

- Python >= 3.8 recommended. Many users install `RDKit`

- All the notebook have code that automatically installs libraries if they are missing.
