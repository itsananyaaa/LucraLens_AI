
# 💎 LucraLens AI
### *AI-Powered Employee Salary Prediction System*

LucraLens AI is an intelligent salary prediction system built using Machine Learning that estimates the expected annual salary of employees in the technology industry based on professional and organizational attributes. The application combines data analysis, statistical techniques, predictive modeling, and an interactive Streamlit interface to provide accurate salary estimations and meaningful insights into global technology salary trends.

This project was developed and submitted as the **Final Project for the AI & Machine Learning Internship conducted at Government Engineering College (GEC), Thrissur.**

---

## 📸 Project Preview

<img width="1318" height="707" alt="ss" src="https://github.com/user-attachments/assets/94e93eb5-78cb-4cbc-b579-895d012ab331" />



---

# 📖 Table of Contents

- Introduction
- Project Objectives
- Features
- Dataset Information
- Machine Learning Pipeline
- Technologies Used
- Installation
- Running the Project
- Project Structure
- Model Performance
- Dataset Features
- Future Improvements
- Author
- Acknowledgements
- License

---

# 🚀 Introduction

Salary estimation has become increasingly important for employees, recruiters, HR professionals, and organizations. Traditional salary estimation often relies on experience and market assumptions, whereas LucraLens AI leverages Machine Learning to provide data-driven salary predictions.

Using historical salary records from the global technology industry, the model learns complex relationships between employee attributes and salary, producing highly accurate salary estimates through an intuitive web interface.

---

# 🎯 Project Objectives

- Predict employee salaries using Machine Learning.
- Analyze global salary trends in the technology industry.
- Compare multiple machine learning algorithms.
- Build an interactive web application using Streamlit.
- Perform statistical and exploratory data analysis.
- Present insights in a visually appealing interface.

---

# ✨ Features

## 🤖 Machine Learning

- Random Forest Regression model
- Linear Regression implementation for comparison
- Salary prediction in USD
- Model evaluation using multiple regression metrics

---

## 📊 Data Analysis

- Experience Level Analysis
- Company Size Analysis
- Employment Type Analysis
- Company Location Analysis
- Salary Distribution
- Correlation Analysis
- Feature Importance Ranking

---

## 📈 Statistical Analysis

Using NumPy:

- Mean Salary
- Median Salary
- Variance
- Standard Deviation
- Percentiles
- Salary Range

---

## 🎨 Interactive Streamlit Dashboard

- Premium Maroon & Gold themed UI
- Responsive layout
- Georgia typography
- Interactive input controls
- Salary prediction interface
- Dataset feature cards
- Real-time prediction
- Machine Learning insight section

---

# 🧠 Machine Learning Pipeline

```
Dataset
      │
      ▼
Data Cleaning
      │
      ▼
One-Hot Encoding
      │
      ▼
Train-Test Split
      │
      ▼
Random Forest Regressor
      │
      ▼
Model Evaluation
      │
      ▼
Model Serialization (.pkl)
      │
      ▼
Streamlit Deployment
```

---

# 📂 Dataset

The project utilizes a publicly available AI & Technology Salary dataset containing salary information from technology professionals across multiple countries.

The dataset includes:

- Employee experience level
- Employment type
- Job title
- Company size
- Company location
- Employee residence
- Remote work ratio
- Salary information
- Work year

---

# 📋 Dataset Features

| Feature | Description |
|----------|-------------|
| work_year | Year in which salary was paid |
| experience_level | Employee experience level |
| employment_type | Type of employment |
| job_title | Employee's job role |
| salary | Gross salary |
| salary_currency | Salary currency |
| salary_in_usd | Salary converted into USD |
| employee_residence | Country of residence |
| remote_ratio | Percentage of remote work |
| company_location | Employer location |
| company_size | Organization size |

---

# 🧮 Exploratory Data Analysis

The project includes:

- Missing value analysis
- Data type inspection
- Descriptive statistics
- Salary distribution visualization
- Correlation heatmap
- Experience vs Salary analysis
- Company Size vs Salary analysis
- Grouped salary statistics

---

# 🤖 Machine Learning Models

## Random Forest Regressor

Used as the primary prediction model because of its ability to capture complex and non-linear relationships between employee attributes and salary.

### Evaluation Metrics

- Mean Absolute Error (MAE)
- Mean Squared Error (MSE)
- R² Score

---

## Linear Regression

Implemented as a baseline model to compare performance with Random Forest Regression.

---

# 📊 Model Performance

| Model | R² Score |
|--------|----------|
| Random Forest Regressor | **0.9934** |
| Linear Regression | **0.6304** |

The Random Forest model significantly outperformed Linear Regression, demonstrating its effectiveness in modeling complex salary prediction problems.

---

# 🛠 Technologies Used

### Programming Language

- Python

### Libraries

- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- Streamlit
- Pickle
- model.pkl : https://drive.google.com/file/d/1c9tpY1ZYBO3tOxUEsgEpgt4GFowwAohz/view?usp=drive_link

---

# 📁 Project Structure

```
LucraLens-AI/
│
├── salaries.csv
├── Employee_Salary_Prediction.ipynb
├── salary_predictor_app.py
├── model.pkl
├── model_columns.pkl
├── requirements.txt
├── README.md
│
├── screenshots/
│     └── home.png
│
└── assets/
```

---

# ⚙️ Installation

Clone the repository

```bash
git clone <repository-url>
```

Move into the project folder

```bash
cd LucraLens-AI
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# ▶️ Running the Application

Launch the Streamlit application

```bash
streamlit run salary_predictor_app.py
```

The application will automatically open in your default browser.

---

# 💡 Future Improvements

Potential enhancements include:

- Salary confidence intervals
- Interactive dashboards
- Country-wise salary maps
- Salary trend forecasting
- Deep Learning models
- Explainable AI (SHAP)
- User authentication
- Cloud deployment
- Model retraining pipeline
- Salary comparison analytics

---

# 👩‍💻 Author

**Ananya Biju**

Computer Science & Engineering Student

Christ College of Engineering

---

# 🎓 Internship Submission

This project was developed and submitted as the **Final Project** for the:

**AI & Machine Learning Internship**

**Government Engineering College (GEC), Thrissur**

The project demonstrates the practical application of data preprocessing, exploratory data analysis, statistical computation, machine learning model development, evaluation, and deployment using Streamlit.

---

# 🙏 Acknowledgements

Special thanks to:

- Government Engineering College (GEC), Thrissur
- AI & Machine Learning Internship Mentors
- Scikit-learn
- Streamlit
- Pandas
- NumPy
- Matplotlib
- Seaborn

for providing the tools and guidance that made this project possible.

---

# 📄 License

This project is intended for educational and academic purposes.

© 2026 Ananya Biju. All Rights Reserved.
