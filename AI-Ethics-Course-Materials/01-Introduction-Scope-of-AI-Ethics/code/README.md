# Code

This folder contains notebooks and supporting assets for the topic.

## Structure
- `notebooks/` - Jupyter notebooks
- `data/` - local datasets (downloaded by notebooks)
- `outputs/` - figures, tables, and derived artifacts
- `src/` - reusable Python utilities (data, metrics, calibration, shift)
- `src/plots.py` - plotting utilities for calibration and risk-coverage
- `src/thresholds.py` - threshold sweeps and cost-sensitive selection
- `run_pipeline.py` - end-to-end evaluation runner
- `requirements.txt` - Python dependencies

## Usage
1. Create and activate a Python environment.
2. Install dependencies with `pip install -r requirements.txt`.
3. Launch Jupyter from the `code/` directory with `jupyter lab`.
4. Open notebooks in `notebooks/`.
5. Run the pipeline with `python run_pipeline.py --out outputs`.
6. Disable plots with `python run_pipeline.py --no-plots` if needed.

Notebooks are configured to read and write data under `data/` and `outputs/`.
