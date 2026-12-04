# LATENT — Aircraft Engine Data Analysis & Visualization

**Umm Al-Qura University · AI3301 Data Analysis and Visualization · Section 6**

- [Final analysis notebook on GitHub](https://github.com/Latent-DAV-project/LATENT/blob/main/notebooks/LATENT_Final.ipynb) — Tasks 1–5, results, and the interactive dashboard.
- [Interactive presentation](https://latent-dav-project.github.io/LATENT/) — Research findings and visualizations.
- [FD001 data](data/) — Training text file and organized workbook.

LATENT DAV explores how sensor readings change across the recorded operating histories of simulated aircraft engines. Using the **NASA C-MAPSS FD001 training dataset**, we move from data preparation and cleaning to statistical analysis and interactive visual exploration.

Our main research question is:

> **How does the relationship between Sensors 9 and 14 vary across engines and across the stages of their recorded operating histories?**

## Project at a glance

| Dataset | Scope |
| --- | --- |
| NASA C-MAPSS FD001 (training histories) | 100 simulated engines |
| Cycle-level observations | 20,631 records |
| Original measured signals | 21 sensors and 3 operating settings |
| Analysis | Data cleaning, transformation, visualization, correlation, hypothesis testing, and exploratory models |

The raw dataset was checked for missing values, duplicate records, duplicate engine–cycle pairs, and unexpected cycle gaps. Seven constant columns were removed for the analysis, while all 20,631 cycle records were retained.

## Research approach

The finalized notebook contains the full workflow across **Tasks 1–5**: data understanding; cleaning and validation; reshaping and transforming data; comparing distributions and sensor relationships; engine-level and stage-level statistical analysis; time-series visualization; and an interactive six-part dashboard.

The analysis includes Pearson and Spearman correlations, a paired Wilcoxon signed-rank test, IQR and Z-score statistical screening, exploratory linear regression, and K-Means grouping. Each method is interpreted in the context of the simulated data.

## Selected findings

The pooled Pearson correlation between Sensors 9 and 14 was **r = 0.963**, but the average correlation computed separately within the 100 engines was **r = 0.652**. The relationship therefore differs across individual engine histories.

For **90 of 100 engines**, the within-engine correlation was higher in the Late stage than in the Early stage. The mean within-engine correlations were **0.090 (Early)**, **0.305 (Middle)**, and **0.636 (Late)**. A paired, one-sided Wilcoxon signed-rank test provided statistical evidence of a positive shift (**W = 4,916**, **p ≈ 1.01 × 10⁻¹⁶**).

These are **descriptive results from simulated operating histories**, not validated aircraft fault detection or operational predictions. In particular, retrospective remaining useful life (RUL) is derived from the *known final recorded cycle* of each engine, and statistical outliers or K-Means clusters are not confirmed fault or health labels.

## Run the analysis

Open the [final notebook in Google Colab](https://colab.research.google.com/github/Latent-DAV-project/LATENT/blob/main/notebooks/LATENT_Final.ipynb) and select **Runtime → Run all**. The notebook downloads the two FD001 inputs from GitHub. For the presentation archive and local viewing instructions, see the [presentation folder](presentation/).

## Repository structure

```text
LATENT/
├── data/                       # FD001 inputs
├── notebooks/
│   └── LATENT_Final.ipynb
├── presentation/               # Interactive presentation website package
├── src/                        # Supporting source files
└── .github/workflows/          # Presentation publishing workflow
```

The five team members also used individual branches during development. The consolidated final notebook in `main` is the authoritative analysis version.

## Team collaboration and contribution evidence

The project was developed by five team members using individual GitHub branches. The links below connect the task allocation to the available source files and commit histories.

| Team member | Assigned work | Individual work and history |
| --- | --- | --- |
| Ghufran | Task 1 — Data Understanding; Task 4, Part A — Bivariate Analysis | [Branch](https://github.com/Latent-DAV-project/LATENT/tree/Ghufran) · [Commits](https://github.com/Latent-DAV-project/LATENT/commits/Ghufran) |
| Fajr | Task 2 — Data Wrangling and Cleaning | [Branch](https://github.com/Latent-DAV-project/LATENT/tree/Fajr) · [Commits](https://github.com/Latent-DAV-project/LATENT/commits/Fajr) |
| Bushra | Task 3 - Data Transformation & Univariate EDA | [Branch](https://github.com/Latent-DAV-project/LATENT/tree/Bushra) · [Commits](https://github.com/Latent-DAV-project/LATENT/commits/Bushra) |
| Mayar | Task 4, Part B — Statistical Analysis and Hypothesis Testing | [Notebook](https://github.com/Latent-DAV-project/LATENT/blob/Mayar/notebooks/04_bivariate_analysis.ipynb) · [Branch](https://github.com/Latent-DAV-project/LATENT/tree/Mayar) · [Commits](https://github.com/Latent-DAV-project/LATENT/commits/Mayar) |
| Alanoud | Task 5 — Advanced Visualization | [Branch](https://github.com/Latent-DAV-project/LATENT/tree/Alanoud) · [Commits](https://github.com/Latent-DAV-project/LATENT/commits/Alanoud) |

Mayar's Task 4 Part B is documented in a shared Task 4 notebook that also includes Part A for context. Ghufran uploaded the file to GitHub on Mayar's behalf; the upload is not a commit authored by Mayar.

The [consolidated final notebook](https://github.com/Latent-DAV-project/LATENT/blob/main/notebooks/LATENT_Final.ipynb) contains the combined project deliverable. Individual branch histories document work recorded in GitHub; commit counts do not measure the amount of work completed by each team member.

## Academic context

Created by a team of five Artificial Intelligence students at **Umm Al-Qura University** for a Data Analysis & Visualization course.

**Tools:** Python, pandas, NumPy, Matplotlib, SciPy, scikit-learn, Plotly, ipywidgets, Jupyter / Google Colab, and GitHub.
