# 🧠 Breast Cancer Prediction Web App

A **Machine Learning powered web application** built with **Django** that predicts whether a breast tumor is **Benign** or **Malignant** using medical features from the Breast Cancer dataset.

The application integrates a trained **XGBoost machine learning model** with a **Django backend** and provides a simple web interface where users can enter tumor features and get prediction results with probability.

---

# 🚀 Features

* Predict **Breast Cancer Tumor Type**
* Built with **Django Web Framework**
* Uses **Machine Learning Model (XGBoost)**
* Displays **Prediction Probability**
* Simple and clean **Web Interface**
* Easy to run locally

---

# 🧬 Dataset

This project uses the **Breast Cancer Wisconsin Dataset**.

The dataset contains **30 numerical features** extracted from digitized images of breast mass cell nuclei.

Examples of features:

* Mean Radius
* Mean Texture
* Mean Perimeter
* Mean Area
* Mean Smoothness
* Compactness
* Concavity
* Symmetry
* Fractal Dimension

Target Classes:

* **Benign (0)** → Non-Cancerous
* **Malignant (1)** → Cancerous

---

# 🏗️ Project Architecture

Application flow:

```
User (Browser)
      │
      ▼
HTML Form (home.html)
      │
      ▼
Django View (views.py)
      │
      ▼
Prediction Function (predict.py)
      │
      ▼
Trained ML Model (xgboost_breast_cancer_model.pkl)
      │
      ▼
Prediction Result + Probability
      │
      ▼
Result Displayed to User
```

---

# 📁 Project Structure

```
BREAST-CANCER-PREDICTION-DJANGO
│
├── ai_model
│   ├── __init__.py
│   ├── predict.py
│   └── xgboost_breast_cancer_model.pkl
│
├── aiwebsite
│   └── aiwebsite
│       ├── __init__.py
│       ├── asgi.py
│       ├── settings.py
│       ├── urls.py
│       └── wsgi.py
│
├── predictor
│   ├── migrations
│   ├── templates
│   │   └── home.html
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   └── views.py
│
├── manage.py
├── db.sqlite3
├── requirements.txt
│
├── breast-cancer.csv
├── main.ipynb
├── main_P.ipynb
├── test_model.py
│
└── venv
```

---

# ⚙️ Installation

### 1️⃣ Clone the repository

```
git clone https://github.com/BenyaminSaeediSE/breast-cancer-prediction-django.git
```

### 2️⃣ Go to project folder

```
cd breast-cancer-prediction-django
```

### 3️⃣ Create virtual environment

```
python -m venv venv
```

### 4️⃣ Activate virtual environment

Windows:

```
venv\Scripts\activate
```

Mac/Linux:

```
source venv/bin/activate
```

### 5️⃣ Install dependencies

```
pip install -r requirements.txt
```

### 6️⃣ Run migrations

```
python manage.py migrate
```

### 7️⃣ Run the server

```
python manage.py runserver
```

### 8️⃣ Open browser

```
http://127.0.0.1:8000/
```

---

# 🧠 Machine Learning Model

Model Used:

```
XGBoost Classifier
```

Features:

```
30 Medical Features
```

Output:

```
0 → Benign
1 → Malignant
```

The trained model is stored in:

```
ai_model/xgboost_breast_cancer_model.pkl
```

---

# 🧰 Tech Stack

Programming Language

* Python

Backend Framework

* Django

Machine Learning

* XGBoost
* Scikit-learn
* NumPy
* Pandas

Frontend

* HTML
* CSS

Development

* Jupyter Notebook

---

# 👨‍💻 Author

Benamin Saeedi Kakhky

Machine Learning & Python Developer

