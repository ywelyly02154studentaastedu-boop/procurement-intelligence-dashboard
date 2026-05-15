# Procurement Intelligence Dashboard

## Project Overview
This project analyses supply chain order fulfillment delay risk using data analytics and machine learning.

The dashboard supports procurement and logistics decision-making by evaluating supplier reliability, monitoring fulfillment performance, and predicting delay risk.

## Dataset
Supply Chain Order Fulfillment Delay Risk Dataset  
Records: 2,800  
Format: CSV  
Type: Synthetic and anonymized

## Project Objectives
- Analyse supply chain order data.
- Evaluate supplier reliability.
- Identify delay-risk drivers.
- Build procurement and fulfillment KPIs.
- Apply machine learning to predict delay risk.
- Create an interactive dashboard for decision support.

## Tools Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Plotly

## Main Outputs
- Data cleaning results
- Procurement KPIs
- Supplier reliability analysis
- Delay risk analysis
- Machine learning model comparison
- Feature importance
- Interactive dashboard

## How to Run

### Step 1: Create Virtual Environment

```bash
python -m venv .venv
```

This creates an isolated Python environment for the project dependencies.

### Step 2: Activate Virtual Environment

**On Windows (PowerShell):**
```bash
.venv\Scripts\Activate.ps1
```

**Or use Command Prompt:**
```bash
.venv\Scripts\activate.bat
```

### Step 3: Install Requirements

```bash
pip install -r requirements.txt
```

This installs:
- pandas, numpy - Data manipulation
- matplotlib, seaborn, plotly - Visualization
- scikit-learn - Machine Learning
- streamlit - Dashboard framework
- joblib - Model saving

### Step 4: Run Full Analysis

```bash
python main.py
```

This will:
1. Load the raw CSV data from `data/raw/`
2. Clean and preprocess the data
3. Generate KPIs and supplier analysis
4. Train machine learning models
5. Create visualizations
6. Save results to `outputs/` folder

**Expected outputs:**
- `outputs/tables/` - CSV results (KPIs, model metrics, etc.)
- `outputs/charts/` - PNG visualizations
- `data/processed/` - Cleaned dataset
- `models/` - Trained ML model

### Step 5: Launch Dashboard

```bash
streamlit run dashboard/app.py
```

**Terminal Output:**
```
Welcome to Streamlit!

2026-05-15 16:11:21.003 Uvicorn server started on 0.0.0.0:8501

You can now view your Streamlit app in your browser.

Local URL: http://localhost:8501
Network URL: http://192.168.1.5:8501
```

### Step 6: Open in Browser

Open your browser and navigate to:
```
http://localhost:8501
```

The dashboard will load with all the interactive visualizations and KPI metrics.

---

## How the Dashboard Works

### What is Streamlit?

Streamlit is a Python library that converts Python scripts into interactive web applications without requiring HTML/CSS/JavaScript knowledge.

**Process:**
1. You run `streamlit run dashboard/app.py`
2. Streamlit starts a local web server on port 8501
3. Your app loads the cleaned data from `data/processed/cleaned_procurement_data.csv`
4. Interactive components render in the browser:
   - **KPI Cards** - Total orders, delay %, on-time %
   - **Filters** - Supplier reliability, order risk level
   - **Charts** - Plotly interactive visualizations
   - **Tabs** - Multiple analysis views

### Dashboard Features

1. **Overview Tab**
   - Delay risk distribution
   - Urgency level analysis

2. **Supplier Evaluation Tab**
   - Supplier reliability levels
   - Performance metrics

3. **Order Risk Analysis Tab**
   - Processing time vs delay
   - Shipping distance impact
   - Inventory analysis

4. **Machine Learning Tab**
   - Model comparison (Logistic Regression, Decision Tree, Random Forest)
   - Classification metrics
   - Feature importance chart

5. **Recommendations Tab**
   - Business insights based on data

---

## Project Structure

```
procurement_intelligence_dashboard/
│
├── data/
│   ├── raw/                              # Original CSV dataset
│   └── processed/                        # Cleaned data
│
├── scripts/
│   ├── data_loading.py                   # Load CSV data
│   ├── data_cleaning.py                  # Data preprocessing
│   ├── eda_analysis.py                   # KPI calculations
│   ├── supplier_evaluation.py            # Supplier metrics
│   ├── machine_learning.py               # ML models
│   └── visualization.py                  # Matplotlib charts
│
├── dashboard/
│   └── app.py                            # Streamlit dashboard
│
├── outputs/
│   ├── tables/                           # CSV results
│   └── charts/                           # PNG visualizations
│
├── models/
│   └── best_delay_prediction_model.pkl   # Trained ML model
│
├── main.py                               # Main analysis script
├── requirements.txt                      # Python dependencies
└── README.md                             # This file
```

---

## Business Value

The project supports proactive procurement and logistics decisions by identifying high-risk orders before delays happen.
