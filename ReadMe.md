# 📘 Linear & Polynomial Regression — Predicting Car MPG

This project demonstrates **Linear Regression** and **Polynomial Regression (Quadratic)** to predict **MPG (Miles Per Gallon)** based on a car’s **Horsepower** using the Auto MPG dataset from UCI Machine Learning Repository.

It includes:

* Data loading & preprocessing
* Model training (Linear & Polynomial)
* Visualization of both models
* Model evaluation (MSE, R²)
* Interactive prediction loop

---

## 📂 Dataset

**Source:**
UCI Machine Learning Repository – Auto MPG Dataset
[https://archive.ics.uci.edu/ml/machine-learning-databases/auto-mpg/auto-mpg.data](https://archive.ics.uci.edu/ml/machine-learning-databases/auto-mpg/auto-mpg.data)

**Features Used:**

* Horsepower (input)
* MPG (output)

---

## 🚀 Technologies Used

* Python
* NumPy
* Pandas
* Matplotlib
* Scikit-learn

---

## 📦 Installation

### 1️⃣ Create Virtual Environment

```
python -m venv venv
```

### 2️⃣ Activate it

Windows:

```
venv\Scripts\activate
```

### 3️⃣ Install Dependencies

```
pip install numpy pandas matplotlib scikit-learn
```

---

## ▶️ Run the Project

```
python main.py
```

The script will:
✔ Load & clean dataset
✔ Train Linear + Polynomial Regression models
✔ Plot both regression lines
✔ Display model performance
✔ Allow user to enter horsepower for predictions

---

## 📊 Output Visuals

### Linear Regression

Shows a straight-line relationship between **Horsepower vs MPG**.

### Polynomial Regression

Shows a smooth curved relationship, capturing nonlinear behavior.

---

## 📈 Model Evaluation Metrics

* **Mean Squared Error (MSE)**
* **R-squared (R²)**
* Difference in MSE (Polynomial vs Linear)

Polynomial regression gives a **better fit** due to the nonlinear pattern in the dataset.

---

## 🎯 Features

* Clean and simple code structure
* Real-time predictions through input loop
* Interactive ML demo for beginners
* Professional-level regression visualizations

---

## 🧠 What I have Learn

* How to load real datasets
* How to preprocess numerical data
* How to implement Linear Regression
* How to implement Polynomial Regression
* How to visualize model performance
* How to evaluate ML models

---