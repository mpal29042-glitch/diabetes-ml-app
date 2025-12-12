# 🩺 Diabetes Risk Prediction (Machine Learning + Streamlit)

An end-to-end Machine Learning system that predicts the risk of diabetes based on medical parameters such as Glucose level, BMI, Age, Insulin, and more.  
The project includes EDA, feature analysis, model training, evaluation, and a fully functional Streamlit web application.

---

## ⭐ 1) Problem Statement

Diabetes is one of the most common chronic diseases today — early prediction can prevent complications and lifelong medication.

This project aims to:

- Build an explainable ML pipeline  
- Explore the dataset and extract insights  
- Select a simple but effective baseline model  
- Deploy the system as a lightweight Streamlit web app  
- Make the entire workflow reproducible for recruiters & developers  

Given basic health parameters, the model predicts:  
**“Diabetic” or “Non-Diabetic”**

---

## 📊 2) Dataset Description

Dataset: **PIMA Indians Diabetes Dataset (Kaggle)**  
Target Population: Female patients of Pima Indian heritage.

| Feature | Description |
|--------|-------------|
| Pregnancies | Number of times pregnant |
| Glucose | Plasma glucose concentration |
| BloodPressure | Diastolic blood pressure (mm Hg) |
| SkinThickness | Triceps skin fold thickness (mm) |
| Insulin | 2-Hour serum insulin (mu U/ml) |
| BMI | Body mass index |
| DiabetesPedigreeFunction | Hereditary diabetes score |
| Age | Age in years |
| Outcome | 1 = diabetic, 0 = non-diabetic |

**Samples:** 768  
**Input Features:** 8  
**Target:** Outcome  

---

## 🧪 3) Exploratory Data Analysis (EDA)

Key observations:

- **Glucose** and **BMI** show the strongest correlation with diabetes  
- Higher glucose levels → higher probability of diabetes  
- **Age** shows a mild positive trend  
- **Insulin** has many zero values → treated as missing proxies  
- No single feature alone can classify outcome → ML required  

These insights influenced the model design and preprocessing strategy.

---

## 🤖 4) Model Selection & Training

Multiple baseline algorithms were tested.  
Final choice: **Logistic Regression** because it is:

- Excellent for binary classification  
- Fast and lightweight  
- Easy to interpret (important for medical use cases)  
- Strong baseline for clinical datasets  

Dataset split: **80% Train / 20% Test**  
Model exported as: `model.pkl`

---

## 🌐 5) Deployment — Streamlit Web App

A minimal Streamlit interface was built to make predictions accessible.

### ✔ Key Features:
- Real-time predictions using the trained model  
- User inputs medical parameters  
- Output displayed in simple, human-readable form  
- Clean, distraction-free UI  
- Works locally in the browser  

**Premium Clinical UX Goal:**  
Convert a technical ML prediction into a simple actionable message for normal users.

---

## 🔮 6) Conclusion & Future Scope

This project demonstrates the **end-to-end lifecycle** of a real ML system:

- Data exploration  
- Feature understanding  
- Model training  
- Deployment  

### 🚀 Planned Upgrades (Next Version)
- Accept medical reports as **PDF or images**  
- Use **OCR / Vision models** to extract values automatically  
- Zero manual typing → upload lab report → get risk instantly  

This will convert the app into a **fully automated diabetes-risk assistant**.

---

## 📁 Project Structure
diabetes-ml-app/
├── data/
├── model/
│ └── model.pkl
├── app.py
├── notebooks/
├── requirements.txt
└── README.md

## ▶️ Running the App

Install dependencies:
```bash
pip install -r requirements.txt
Run Streamlit app:

bash
Copy code
streamlit run app.py

⭐ If you find this useful, consider giving the repository a star!

---

## © Copyright

© 2025 Manish Pal.  
This project is intended for educational and personal use.  
Commercial usage, redistribution or republishing without permission is not allowed.

For permissions or inquiries, email: mpal29042@gmail.com
