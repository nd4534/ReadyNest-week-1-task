# 📊 ReadyNest Batch 1 Internship: Week 1 Task — Dataset Analysis & Reporting

An end-to-end, production-ready repository built for the **ReadyNest Corp. Data Analytics Internship**. This project establishes an automated pipeline to ingest, clean, and model structured retail transactions, generating descriptive statistical layers and an interactive multi-page Power BI dashboard deployment.

---

## 📋 Table of Contents
1. [Project Overview](#-project-overview)
2. [Implemented Core Features (Slide Checklist)](#-implemented-core-features-slide-checklist)
3. [Implemented Bonus Features](#-implemented-bonus-features)
4. [Tech Stack Execution](#-tech-stack-execution)
5. [Business Intelligence Insights Report](#-business-intelligence-insights-report)
6. [Local Deployment & Verification Guide](#-local-deployment--verification-guide)
7. [Task Directory Structure](#-task-directory-structure)

---

## 📌 Project Overview
This repository satisfies the requirements for the **Week 1 Task: Dataset Analysis & Reporting**. The objective is to analyze a comprehensive global transactional dataset from ReadyNest Corp., perform advanced exploratory data analysis (EDA), engineer a resilient backend data pipeline, and construct an enterprise-grade interactive dashboard to effectively communicate operational risks and growth vectors.

---

## 🚀 Implemented Core Features (Slide Checklist)

Every feature module explicitly requested on the orientation slide has been fully developed and integrated:

* **📁 Data Loading:** Integrated an automated ingestion stream via Python Pandas configured to load large-scale structured transactional CSV datasets directly into vector dataframes, smoothly overcoming memory boundaries.
* **🧹 Data Cleaning:** * Addressed string field irregularities and dropped duplicate components.
  * Extracted and removed structural noise columns containing incomplete spatial vectors (`Postal Code`).
  * Enforced rigid type-casting parameters (`pd.to_numeric`) with coercive error catch blocks to handle non-numeric data entry bugs across continuous matrices.
  * Resolved regional datetime format warnings via explicit `dayfirst=True` execution layers, smoothly standardizing `DD-MM-YYYY` data strings into clean `datetime64[ns]` fields.
* **📊 Descriptive Statistics ($\Sigma$ / Sigma):** Computes core mathematical metrics including the total active transaction populations (`count`), mathematical averages (`mean`), dispersion metrics (`std`), and data boundaries (`min`, `max`), alongside percentile groupings (`25%`, `50% / Median`, `75%`) to construct a reliable Five-Number Summary grid.
* **📈 Univariate Analysis:** Renders high-resolution distribution histograms (`profit_distribution.png`) equipped with strict axis limits to evaluate normal transaction profiles while handling extreme regional performance variations.
* **📉 Bivariate Analysis:** Deploys a multi-graph suite isolating cross-variable correlations. This includes historical line-graphs tracking monthly revenue trends against net profit changes, alongside high-density scatter plots tracing gross sales against order yields.
* **👁️ Data Visualization:** Programmatically outputs presentation-ready graphics (.png files at 300 DPI) using standard plotting libraries, perfectly structuring color grids to maintain visual hierarchy.
* **💡 Insight Extraction:** Programmatically handles multi-variable data tables to draft an executive business report detailing structural risk vectors, promotional margin leaks, and operational transaction anomalies.
* **🎛️ Interactive Dashboard:** Establishes a responsive, high-fidelity Power BI deployment utilizing explicit KPI matrices, dynamic segmentation widgets, and custom categorical breakdown components to enable drill-down functionality.

---

## 🏆 Implemented Bonus Features

To maximize submission evaluations, the repository incorporates two advanced operational additions listed under the **Bonus Features** track:

1. **🗺️ Geographic Mapping:** Page 1 of the Power BI dashboard includes an interactive geographical bubble map that binds regional coordinates directly to transaction sales volume to visualize market penetration and locate underperforming territories.
2. **⚙️ Automated Reporting Scripts:** The entire reporting pipeline is completely automated. Executing `code.py` programmatically updates files across your workflow—re-cleaning data, calculating statistics, updating diagnostic plots, and writing out business insights files seamlessly.

---

## 🛠️ Tech Stack Execution

The technical architecture is built upon the specific data analytics stack outlined in the internship blueprint:

* **Frontend / Visualizations:** Microsoft Power BI Desktop
* **Analytical Engine / Processing:** Python 3.12+ (Pandas, Matplotlib)
* **Version Control / Repository Hosting:** Git & GitHub

---

## 📑 Business Intelligence Insights Report (`outputs/insights.txt`)

Automated vector scans across the core dataset matrices highlight several critical business takeaways:
1. **Primary Enterprise Driver:** The **Technology** category stands out as the core profitability engine across global markets, leading the business in total net yields.
2. **Promotional Discount Degradation:** Data tracking reveals that promotional discounts exceeding a **20%** threshold experience steep margin decay curves, demonstrating that aggressive retail markdown layers undermine overall margin stability.
3. **Severe Operational Anomaly:** Isolated a massive, single-order transaction loss of **$-\$6,599.98$**. The script captures the precise product parameters, location coordinates, and heavy markdown layers that triggered this financial outlier.
4. **Structural Category Leakage:** While the **Furniture** category maintains a substantial portion (**32.52%**) of raw transactional volume, a sub-category breakdown highlights that the **Tables** product line is underperforming dramatically, driving down overall retail margins.

---

## 🔧 Local Deployment & Verification Guide

### 1. Environment Alignment
Ensure your local terminal runs **Python 3.12+**. Execute the following command to download the baseline computing libraries:

`pip install pandas matplotlib`

### 2. Running the Data Pipeline
To execute the automated ETL process, compute the summary statistics sheets, render the diagnostic plots, and generate the insights report, navigate to your root folder and trigger the script:

`python script/code.py`

### 3. Reviewing the Power BI Workbook
1. Launch **Power BI Desktop**.
2. Open the file: `dashboard/Superstore_Sales_Dashboard.pbix`.
3. To refresh data paths, navigate to **Home** $\rightarrow$ **Transform Data** and re-link the source file parameters to your local repository directory: `E:\readynest_task\outputs\cleaned_dataset.csv`.

---

## 📁 Task Directory Structure

The project directory is structured explicitly to separate code pipelines, raw storage matrices, output reports, and visual dashboards:

readynest_task/
│
├── dataset/
│   └── Global_Superstore2.csv        # Raw transactional data ingestion ledger (~51,000 rows)
│
├── script/
│   └── code.py                       # Core Python pipeline handling ETL and reporting automation
│
├── outputs/
│   ├── cleaned_dataset.csv           # Sanitized dataset (UTF-8 encoded, typecasted parameters)
│   ├── descriptive_statistics.csv    # Full descriptive matrix (Five-Number Summary table)
│   ├── statistical_summary.txt       # Executive aggregate financial KPI checks
│   ├── insights.txt                  # Machine-extracted operational risk anomalies
│   └── charts/
│       ├── profit_distribution.png   # Univariate Distribution: Profit Histogram
│       ├── sales_profit_trend.png    # Bivariate Seasonality: Monthly Trend Line
│       └── sales_vs_profit_scatter.png# Bivariate Correlation: Volumetric Scatter Plot
│
├── dashboard/
│   ├── Superstore_Sales_Dashboard.pbix # Interactive multi-page Power BI Dashboard file
│   ├── dashboard_page1.png           # Visual Capture: Sales & Geographic Overview
│   └── dashboard_page2.png           # Visual Capture: Product Performance & Loss Isolation
│
└── README.md                         # Core project documentation and execution guide