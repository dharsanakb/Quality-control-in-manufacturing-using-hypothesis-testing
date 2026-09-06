# Quality Control in Manufacturing using Hypothesis Testing

An interactive Streamlit dashboard that helps quality engineers check whether machines are producing parts (e.g. bolts) within target specifications, using **One-Sample t-Tests** and tolerance-based inspection.

## 📌 Overview

In manufacturing, small deviations in dimensions like diameter or length can indicate a machine going out of calibration. This app lets you:

- Enter or upload measurement data for multiple machines
- Automatically flag parts that fall outside a tolerance range
- Run a **one-sample t-test** per machine to statistically check if its output mean matches the target specification
- Visualize distributions and trends across machines
- Get a plain-language interpretation of the results

## ✨ Features

- **Two data input modes**
  - Manual entry: type in comma-separated diameter readings per machine
  - File upload: import a CSV or Excel file with `Machine`, `BoltID`, `Diameter_mm` columns
- **Configurable parameters** (via sidebar)
  - Target diameter / mean
  - Tolerance range (±)
  - Significance level (α)
  - Number of machines
- **Bolt-level inspection table** — flags each part as within/out of spec
- **Machine-level summary** — sample size, mean, std dev, % out of spec
- **Hypothesis testing table** — t-statistic, p-value, and Reject/Fail-to-Reject decision for H₀ (machine mean = target)
- **Visualizations**
  - Stacked histogram of diameter distribution by machine
  - Scatter plot of individual bolt diameters by machine and spec status
- **Automated interpretation** summarizing which machines need recalibration

## 🧪 Statistical Method

For each machine, the app tests:

- **H₀:** The machine's mean output diameter equals the target diameter
- **H₁:** The machine's mean output diameter differs from the target diameter

using a **one-sample t-test** (`scipy.stats.ttest_1samp`). If the resulting p-value is less than the chosen significance level (α), H₀ is rejected — suggesting the machine is off-target and may need recalibration. This mirrors standard **Statistical Process Control (SPC)** and **Six Sigma** practices used in real manufacturing quality checks.

## 🛠️ Tech Stack

- [Streamlit](https://streamlit.io/) — web app framework
- [pandas](https://pandas.pydata.org/) / [NumPy](https://numpy.org/) — data handling
- [SciPy](https://scipy.org/) — hypothesis testing
- [Matplotlib](https://matplotlib.org/) / [Seaborn](https://seaborn.pydata.org/) — visualizations

## 🚀 Getting Started

### Prerequisites

- Python 3.8+

### Installation

```bash
git clone https://github.com/dharsanakb/Quality-control-in-manufacturing-using-hypothesis-testing.git
cd Quality-control-in-manufacturing-using-hypothesis-testing
pip install streamlit pandas numpy scipy seaborn matplotlib
```

### Run the app

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`.

## 📂 Data Format (for file upload)

If uploading a CSV/Excel file instead of manual entry, use these columns:

| Machine | BoltID | Diameter_mm |
|---------|--------|-------------|
| M1      | M1_B1  | 10.02       |
| M1      | M1_B2  | 9.98        |
| M2      | M2_B1  | 10.06       |

## 📊 Example Workflow

1. Set your target diameter, tolerance, and significance level in the sidebar
2. Choose how many machines to evaluate
3. Enter diameter readings manually or upload a dataset
4. Review the bolt-level and machine-level summaries
5. Check the hypothesis test results to see which machines are statistically off-target
6. Use the distribution and scatter plots to visually confirm patterns

## 👥 Authors

- Adith Kiran Kumar
- Dharsana K B
- Hampana S S

## 📄 License

No license specified yet. Consider adding one (e.g. MIT) if you plan to share or accept contributions.
