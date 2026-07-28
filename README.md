# 📊 Forecasting Financial Inclusion in Ethiopia

> **A data science project that models, analyzes, and forecasts Ethiopia's digital financial transformation using Global Findex indicators, event impact modeling, and interactive visualization.**

---

## 📖 Project Overview

Financial inclusion plays a critical role in economic growth by enabling individuals and businesses to access formal financial services. Ethiopia has experienced rapid digital financial transformation through initiatives such as **Telebirr**, **M-Pesa Ethiopia**, **Fayda Digital ID**, and the **National Financial Inclusion Strategy (NFIS-II)**.

This project develops a forecasting system that helps policymakers, financial institutions, and development organizations understand how digital financial services are expected to evolve between **2025 and 2027**.

The analysis combines historical financial inclusion indicators, national events, infrastructure developments, and policy interventions to estimate future trends using data-driven forecasting techniques.

---

# 🎯 Business Problem

Selam Analytics has been engaged by a consortium of financial institutions and policymakers to answer several strategic questions:

* What drives financial inclusion in Ethiopia?
* How do policy reforms and digital financial services influence adoption?
* What is the expected trajectory of financial inclusion between 2025 and 2027?
* Which events have the greatest impact on financial inclusion indicators?
* How can uncertainty in future projections be communicated effectively?

---

# 🎯 Project Objectives

The project aims to:

* Explore Ethiopia's financial inclusion ecosystem
* Enrich the provided financial inclusion dataset
* Analyze historical trends and relationships
* Model the impact of major national events
* Forecast financial inclusion indicators for 2025–2027
* Build an interactive Streamlit dashboard for decision-makers

---

# 📂 Project Structure

```text
ethiopia-fi-forecast/

├── dashboard/
│   └── app.py
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   ├── 02_eda.ipynb
│   ├── 04_event_impact.ipynb
│   └── 05_forecasting.ipynb
│
├── reports/
│   └── figures/
│
├── src/
│
├── tests/
│
├── requirements.txt
│
└── README.md
```

---

# 📊 Dataset

The project uses a unified financial inclusion dataset containing four major record types.

| Record Type | Description                                            |
| ----------- | ------------------------------------------------------ |
| Observation | Historical measurements from surveys and reports       |
| Event       | Policies, product launches, infrastructure investments |
| Impact Link | Relationships between events and financial indicators  |
| Target      | National financial inclusion targets                   |

Additional observations and event records were incorporated to improve forecasting performance.

---

# 📈 Financial Inclusion Indicators

The forecasting focuses on two core Global Findex dimensions.

## Access

Measured using:

* Account Ownership Rate
* Mobile Money Account Ownership
* Digital ID Enrollment
* Mobile Network Coverage

---

## Usage

Measured using:

* Digital Payment Activity
* Telebirr Registered Users
* M-Pesa Users
* P2P Transactions
* Mobile Money Activity

---

# 🛠 Methodology

The project follows a structured data science workflow.

## 1. Data Exploration

* Loaded unified dataset
* Explored schema
* Validated data quality
* Reviewed categorical variables
* Identified missing values

---

## 2. Data Enrichment

Additional observations and events were incorporated using publicly available sources including:

* World Bank Global Findex
* National Bank of Ethiopia
* Ethio Telecom
* GSMA
* IMF Financial Access Survey

Each added record includes:

* source
* confidence level
* original quotation
* collection date
* supporting notes

---

## 3. Exploratory Data Analysis

The analysis investigated:

* Financial inclusion trends
* Mobile money growth
* Infrastructure expansion
* Gender-related indicators
* Event timelines
* Correlation analysis
* Data quality assessment

---

## 4. Event Impact Modeling

Major national events were linked to financial inclusion indicators through an Event–Indicator Association Matrix.

Examples include:

* Telebirr Launch
* M-Pesa Ethiopia Launch
* NFIS-II
* Fayda Digital ID
* EthSwitch infrastructure improvements

Each relationship includes:

* impact direction
* impact magnitude
* confidence
* lag period
* estimated effect size

---

## 5. Forecasting

Due to limited historical observations, Linear Regression was selected as a transparent baseline forecasting model.

Forecasts were generated for:

* Account Ownership (Access)
* Digital Payment Usage (Usage)

Projection period:

* 2025
* 2026
* 2027

---

## 6. Scenario Analysis

Three future scenarios were evaluated.

| Scenario    | Description                  |
| ----------- | ---------------------------- |
| Base        | Linear regression prediction |
| Optimistic  | Base forecast +5%            |
| Pessimistic | Base forecast −5%            |

This provides stakeholders with a realistic range of possible future outcomes.

---

# 📊 Dashboard

An interactive Streamlit dashboard was developed to support exploration of the analysis.

Dashboard sections include:

* Overview
* Historical Trends
* Forecasts
* Inclusion Projections

Key features:

* Interactive charts
* Forecast visualization
* Downloadable datasets
* Summary metrics
* Scenario comparison

---

# 📈 Key Results

## Access Forecast

The model predicts continued improvement in account ownership between 2025 and 2027, supported by:

* digital financial services
* policy reforms
* digital identity expansion
* infrastructure investments

---

## Usage Forecast

Digital payment activity is expected to continue growing due to:

* Telebirr expansion
* M-Pesa adoption
* increasing mobile penetration
* improved interoperability
* higher digital payment acceptance

---

# 📊 Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Plotly
* Streamlit
* Scikit-learn
* Jupyter Notebook
* Git
* GitHub

---

# 🚀 Running the Project

## Clone the repository

```bash
git clone https://github.com/Helina-Leul/ethiopia-fi-forecast.git
```

---

## Create a virtual environment

```bash
python -m venv .venv
```

---

## Activate the environment

Windows

```bash
.venv\Scripts\activate
```

Linux / macOS

```bash
source .venv/bin/activate
```

---

## Install dependencies

```bash
pip install -r requirements.txt
```

---

## Launch the dashboard

```bash
streamlit run dashboard/app.py
```

---

# 📌 Project Deliverables

* ✔ Data exploration
* ✔ Data enrichment
* ✔ Exploratory data analysis
* ✔ Event impact modeling
* ✔ Association matrix
* ✔ Financial inclusion forecasting
* ✔ Scenario analysis
* ✔ Interactive dashboard
* ✔ Forecast summary tables
* ✔ Visualizations

---

# ⚠ Limitations

* Limited historical observations for some indicators
* Linear regression assumes continuation of historical trends
* Some event impacts rely on expert assessment
* External macroeconomic shocks are not explicitly modeled
* Scenario analysis illustrates uncertainty rather than formal statistical confidence intervals

---

# 🔮 Future Improvements

Potential enhancements include:

* ARIMA and Prophet forecasting models
* Random Forest and XGBoost regression
* LSTM neural network forecasting
* Regional financial inclusion analysis
* Real-time API integration
* Automated data updates
* Advanced uncertainty estimation
* Interactive filtering by region and gender

---

# 👩‍💻 Author

**Helina Leul**

Software Engineering Student | Data Science & Machine Learning Enthusiast

Interested in:

* Financial Analytics
* Machine Learning
* Artificial Intelligence
* Data Engineering
* Backend Development

---

# 🙏 Acknowledgements

This project was completed as part of the **10 Academy AI Mastery Program**.

Data and contextual information were informed by:

* World Bank Global Findex
* National Bank of Ethiopia
* Ethio Telecom
* GSMA
* IMF Financial Access Survey
* EthSwitch
* Fayda Digital ID

---

# ⭐ Repository Highlights

This project demonstrates:

* End-to-end data science workflow
* Financial sector analytics
* Event impact modeling
* Time series forecasting
* Scenario analysis
* Interactive dashboard development
* Reproducible research practices
* Professional project documentation

It is intended as a portfolio project showcasing practical applications of data science for financial inclusion and digital transformation in emerging markets.

