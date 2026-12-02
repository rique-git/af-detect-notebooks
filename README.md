# AF-Detect Notebooks

Jupyter notebooks from the AF-Detect project on predicting adverse outcomes
(stroke/systemic embolism, cardiovascular death, death, heart failure,
inpatient visits, ACS) in patients with atrial fibrillation.

> **No data is included.** The notebooks were developed on a clinical dataset
> that cannot be shared, and all cell outputs have been stripped. The code is
> provided for transparency and reference only.

This repository was derived from the original (private) repository created
during the project, which also contains the dataset.

## Structure

```
notebooks/
├── constants.py              # Shared variable / outcome lists
├── data_analysis/            # EDA, univariate analysis, variables vs outcomes
├── data_preprocessing/       # Cleaning, outliers, missing data, feature engineering, pipelines
├── data_synthetic/           # Experiments on synthetic data
├── classical_calculators/    # CHARGE-AF, CHA2DS2-VASc, HAS-BLED, GARFIELD-AF baselines
├── models/                   # Model development, evaluation, feature importance, SHAP, rank fusion
├── statistical_tests/        # Statistical comparison of models
└── figures/                  # Helper notebooks for figures
```

Notebook numbers reflect the order they were created in during the project.

## Running

Notebooks expect the data under a `data/` directory at the repository root
(`data/raw`, `data/interim`, `data/processed`), which is git-ignored:

```bash
pip install -r requirements.txt
jupyter lab
```

## License

All rights reserved. This code is shared for reference only; it may not be
reused, modified or redistributed without permission. Contributions are not
accepted. See [LICENSE](LICENSE).
