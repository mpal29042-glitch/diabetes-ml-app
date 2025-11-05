Diabetes Risk Prediction (Machine Learning + Streamlit)
1) Problem Statement

Diabetes is one of the most common chronic diseases globally — and early prediction can avoid life-long medication and complications.

This project builds a Machine Learning based Diabetes Risk Prediction System.

Given basic medical parameters (like Glucose level, BMI, Age, Insulin etc.) the model predicts whether a person is likely to have diabetes.

The goal was to:

build an explainable ML pipeline end-to-end

explore the dataset, extract insights

select a simple but effective model

deploy the model as a small usable web app (Streamlit)

make the entire work reproducible for recruiters, hiring managers and public

2) Dataset Description

The dataset used is the popular PIMA Indians Diabetes Dataset from Kaggle.

It contains medical diagnostic measurements of female patients of Pima Indian origin.

Total Samples: 768
Total Features: 8 input features
Target: Outcome (1 = diabetic, 0 = non-diabetic)

Feature	Description
Pregnancies	Number of times pregnant
Glucose	Plasma glucose concentration
BloodPressure	Diastolic blood pressure (mm Hg)
SkinThickness	Triceps skin fold thickness (mm)
Insulin	2-Hour serum insulin (mu U/ml)
BMI	Body mass index (weight in kg/(height in m)^2)
DiabetesPedigreeFunction	Diabetes hereditary score
Age	Patient age in years
Outcome	Target label (1 = has diabetes, 0 = no diabetes)
3) EDA (Exploratory Data Analysis)

Before building any model, the dataset was explored to understand the patterns:

Glucose and BMI showed the strongest association with diabetes.

Patients with high Glucose levels were more likely to be labelled as diabetic.

Age also had a mild positive trend — older people had slightly higher risk.

Insulin values had many zero values — which indicates missing data representation.

No single feature alone can perfectly separate classes — hence ML is needed.

These observations supported the intuition that multiple features together drive diabetes risk — not any single value.

4) Model Selection & Training

Multiple baseline ML algorithms were evaluated for this problem.
For the first version of the system, Logistic Regression was used.

Why Logistic Regression?

works very well on binary classification

fast to train even on low hardware (my Mac)

easy to interpret coefficients

acts as a strong baseline for medical datasets

The model was trained on 80/20 train–test split. After training, a serialized model file (model.pkl) was generated — this file is used by the Streamlit app to make predictions in real-time.

5) Deployment (Streamlit Web App)

To make the model accessible to non-technical users, a lightweight Streamlit web application was developed.

The user can simply input medical parameters (Glucose, BMI, Pregnancy count, Insulin etc.), and the app returns a clear, human-readable risk output.

Key deployment points:

Backend uses the trained model.pkl file.

UI is intentionally minimal and distraction-free.

Anyone can open the app locally in browser.

Model inference is real-time (< 100ms per prediction).

This enables a “Premium Clinical UX”:
technical prediction → converted into simple actionable sentence → usable by normal people.

6) Conclusion & Future Scope

This project demonstrates the full end-to-end life cycle of a real Machine Learning system — dataset understanding, EDA, model building, and an actual deployable web interface.

The current model already gives a usable & practical “Diabetes Risk Prediction” experience.

Future Scope (Next Version)

A major upgrade planned is to make the system accept medical reports as images (PDF or photo).
The app will automatically extract medical values (Glucose / Insulin / BMI etc.) using OCR / Vision models — and then run prediction.

This will convert the ML app into a zero-manual-input product — just upload a lab report photo → get diabetic risk instantly.