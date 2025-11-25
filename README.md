# 🏏 WASP – Win Probability Model for IPL (Ball-by-Ball Prediction)

A complete, end-to-end **Win Probability (WASP) Model** for IPL chases — built using Cricsheet ball-by-ball data.  
This project replicates the win-percentage graphs seen on TV broadcasts (Star Sports, Cricinfo, etc.)

---

## 📌 Project Highlights

### ✔ Real-Time Win Probability (0–100%)
Predicts the chasing team’s win % **at every ball**.

### ✔ Worm Graph (Win Probability Curve)
Visualizes how the match momentum shifted over time.

### ✔ Flip Moment Detection
Automatically detects key balls where the match drastically turned.

### ✔ Machine Learning Models
- Logistic Regression (baseline)
- XGBoost Classifier (advanced)

### ✔ 130k+ Ball-by-Ball Features
Cleaned from Cricsheet JSON → structured into model-ready features.

---

## 📂 Project Structure

```
wasp-win-probability-project/
│
├── data/
│   ├── raw/                     # Raw Cricsheet JSON (not included)
│   ├── processed/
│   │   ├── ipl_ball_by_ball.csv
│   │   └── wasp_features.csv
│
├── notebooks/
│   ├── 00_data_conversion.ipynb
│   ├── 01_feature_engineering.ipynb
│   ├── 02_model_training.ipynb
│   ├── 03_win_probability_plots.ipynb
│   └── 04_final_wasp_report.ipynb
│
├── models/
│   ├── logistic_model.pkl
│   ├── xgboost_model.pkl
│   └── scaler.pkl
│
├── src/
│   ├── convert_json.py
│   ├── build_features.py
│   ├── train_model.py
│   └── utils.py
│
├── reports/
│   └── figures/
│        └── winprob_match_<id>.png
│
├── requirements.txt
└── README.md
```

---

## ⚙️ Workflow Summary

### 1️⃣ Convert JSON → Ball-by-Ball CSV  
Notebook: **00_data_conversion.ipynb**

- Extracts all deliveries  
- Creates one unified dataset `ipl_ball_by_ball.csv`

### 2️⃣ Feature Engineering  
Notebook: **01_feature_engineering.ipynb**

Creates WASP features like:
- Cumulative runs, wickets  
- CRR, RRR  
- Balls remaining, runs remaining  
- Wickets in hand  
- Target + overs left  

Result → `wasp_features.csv` (133k rows)

### 3️⃣ Train Models  
Notebook: **02_model_training.ipynb**

Results:
- Logistic Regression → **AUC ~0.90**  
- XGBoost Model → **AUC ~0.88**

### 4️⃣ Win Probability Plot  
Notebook: **03_win_probability_plots.ipynb**

Outputs:
- Win probability curve  
- Flip-moment table  
- Saved plot as PNG  

---

## 📈 Sample Win Probability Graph  
*(Example from Notebook 03)*  

![Win Probability Example](reports/figures/winprob_match_example.png)

---

## 🚀 Streamlit App (Real-Time WASP Predictor)

Run locally:

```bash
streamlit run app.py
```

---

## 📘 Data Source  
All IPL ball-by-ball JSON files:  
https://cricsheet.org/

---

## 🏁 Conclusion

This project successfully replicates WASP-style win probability used in TV broadcasts and cricket analytics platforms.  
It provides:
- realtime probability,
- momentum shifts,
- predictive modelling,
- rich visual interpretation of T20 chases.

---

## ⭐ Author  
**Abdul Razak Bilal**  
Data Analyst • Cricket Analytics Enthusiast  
LinkedIn: https://www.linkedin.com/in/abdul-razak-bilal/
