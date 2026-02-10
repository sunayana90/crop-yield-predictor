# 🌾 Crop Yield Prediction System

An end-to-end **Machine Learning + FastAPI web application** that predicts
**crop yield (tons per hectare)** based on agricultural and environmental factors.

This project demonstrates a **complete production ML workflow** including
data preprocessing, model training, hyperparameter tuning, deployment, and UI integration.

---

# 🚀 Features

* Predict crop yield using:

  * Crop type
  * State
  * Season
  * Annual rainfall
  * Cultivation area
* Machine Learning model trained with **GridSearchCV hyperparameter tuning**
* Proper **categorical encoding with OneHotEncoder**
* **Log-transformed target** for realistic predictions
* **FastAPI backend** for real-time inference
* **Interactive web UI** with dropdown selections
* Deployment-ready structure

---

# 🧠 Machine Learning Pipeline

### Data Processing

* Handled missing values and cleaned dataset
* Feature engineering:

  * Created time-based feature (`Year_since_start`)
* One-Hot Encoding for:

  * Crop
  * Season
  * State

### Target Transformation

* Applied:

```python
y = log1p(Yield)
```

to reduce skewness and improve prediction stability.

### Model Training

Tested multiple regression models:

* Linear Regression
* Ridge Regression
* Random Forest
* Gradient Boosting
* Extra Trees
* **XGBoost (best performance)**

Used **GridSearchCV with cross-validation** to find optimal hyperparameters.

---

# 🏗️ Tech Stack

**Machine Learning**

* Python
* NumPy
* Pandas
* Scikit-learn
* XGBoost

**Backend**

* FastAPI
* Uvicorn

**Frontend**

* HTML, CSS, JavaScript

**Deployment Ready**

* Pickle model serialization
* Virtual environment support
* requirements.txt included

---

# 📂 Project Structure

```
crop-yield-ml/
│
├── model/
│   ├── crop_yield_model.pkl
│   └── encoder.pkl
│
├── app/
│   └── main.py
│
├── ui/
│   └── ui.html
│
├── notebook/
│   └── Crop_Yield_EDA.ipynb
│
└── requirements.txt
```

---

# ▶️ How to Run Locally

## 1️⃣ Create virtual environment

```bash
python -m venv venv
```

Activate:

```bash
venv\Scripts\activate
```

---

## 2️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

---

## 3️⃣ Run FastAPI server

```bash
uvicorn app.main:app --reload
```

Open in browser:

```
http://127.0.0.1:8000
```
---

# 📊 Model Evaluation

* Used **R² score, MAE, RMSE**
* Applied **cross-validation** for stability
* Log transformation removed **extreme unrealistic predictions**

---

# 🎯 Learning Outcomes

This project demonstrates:

* Real-world **ML problem solving**
* Proper **data leakage prevention**
* Hyperparameter tuning using **GridSearchCV**
* End-to-end **ML deployment with FastAPI**
* Building **user-friendly prediction UI**

---

# 🔮 Future Improvements

* Deploy on **AWS / Render**
* Add **real-time weather API**
* Include **model explainability (SHAP)**
* Support **district-level predictions**
* Add **dashboard with analytics charts**

---

# 👩‍💻 Author

**Sunayana Yadav**
AI / Machine Learning Enthusiast
Passionate about building **real-world ML applications**.

---

# ⭐ If you like this project

Give it a **star ⭐ on GitHub** and feel free to contribute!
