# 📊 Student Performance Analytics Dashboard

An end-to-end, data-driven analytics project designed to identify the key drivers of student academic success and provide educational stakeholders with actionable, interactive insights.

[![Streamlit App](https://static.streamlit.io/badge-gradient.svg)](#)
[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

---

## 📑 Table of Contents
1. [Project Overview](#-project-overview)
2. [Business Problem](#-business-problem)
3. [Project Objectives](#-project-objectives)
4. [Dataset Description](#-dataset-description)
5. [Tools & Technologies Used](#-tools--technologies-used)
6. [Project Structure](#-project-structure)
7. [Installation & Setup](#-installation--setup)
8. [Usage](#-usage)
9. [Dashboard Features](#-dashboard-features)
10. [Key Insights](#-key-insights)
11. [Strategic Recommendations](#-strategic-recommendations)
12. [Future Improvements](#-future-improvements)
13. [Author](#-author)

---

## 📖 Project Overview
This project profiles student behavioral, demographic, and educational environment factors using a dataset of **6,607 student records**. It features a narrative-driven **Jupyter Notebook** executing structured exploratory data analysis (EDA), and an interactive **Streamlit web application** utilizing **Plotly** to allow stakeholders to filter data and discover trends dynamically.

---

## 🎯 Business Problem
Educational institutions struggle to proactively support at-risk students and allocate resources effectively. Without empirical, data-driven analysis, changes to school policy, study programs, or hardware distribution are often based on intuition rather than data, which can lead to inefficient spending and stagnant student performance.

---

## 🎯 Project Objectives
* **Data Profiling**: Analyze student demographics and identify performance baselines.
* **Quantify Study Habits**: Evaluate the mathematical correlation between independent study hours, attendance rates, and final exam scores.
* **Environment Assessment**: Measure the influence of school type (public vs. private), internet access, and teacher quality.
* **Interactive Tooling**: Deploy a fast, responsive Streamlit dashboard for non-technical stakeholders to slice and dice data.

---

## 📊 Dataset Description
The dataset `StudentPerformanceFactors.csv` consists of **6,607 rows** and **20 columns**, containing:
* **Numerical Metrics**: `Hours_Studied`, `Attendance` (%), `Sleep_Hours`, `Previous_Scores`, `Tutoring_Sessions`, `Physical_Activity` (hrs/week), and the target variable `Exam_Score`.
* **Categorical Categories**: `Gender`, `School_Type`, `Parental_Involvement`, `Access_to_Resources`, `Motivation_Level`, `Internet_Access`, `Teacher_Quality`, `Parental_Education_Level`, and `Distance_from_Home`.

---

## 🛠️ Tools & Technologies Used
* **Data Manipulation**: `Python 3`, `Pandas`, `NumPy`
* **Static Visualizations**: `Matplotlib`, `Seaborn`
* **Interactive Dashboard**: `Streamlit`
* **Interactive Charts**: `Plotly Express`
* **Version Control**: `Git` & `GitHub`

---

## 📁 Project Structure
```text
Student-Performance-Dashboard/
│
├── data/
│   ├── StudentPerformanceFactors.csv              # Raw immutable dataset
│   └── StudentPerformanceFactors_Cleaned.csv      # Processed clean dataset
│
├── notebooks/
│   └── student_analysis.ipynb                    # Structured analysis notebook
│
├── images/                                       # High-res charts exported for reports
│   ├── exam_score_distribution.png
│   ├── relationship_hours_vs_score.png
│   ├── relationship_attendance_vs_score.png
│   ├── relationship_parental_involvement_vs_score.png
│   ├── gender_distribution.png
│   ├── relationship_motivation_vs_score.png
│   ├── learning_environment_vs_score.png
│   ├── correlation_heatmap.png
│   └── exam_score_outliers.png
│
├── app.py                                        # Interactive Streamlit application
├── README.md                                     # Project documentation
├── requirements.txt                              # Required dependencies
└── .gitignore                                    # File exclusion list
```

---

## 💻 Installation & Setup

1. **Clone the Repository**:
   ```bash
   git clone https://github.com/Nagesh1705/Student-Performance-Dashboard.git
   cd Student-Performance-Dashboard
   ```

2. **Create a Virtual Environment**:
   ```bash
   python -m venv venv
   # On Windows
   venv\Scripts\activate
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

---

## 🚀 Usage

### 1. Run the Jupyter Notebook
Open and run all cells in the analysis notebook to view the data pipeline, statistical reasoning, and static visualization exports:
```bash
jupyter notebook notebooks/student_analysis.ipynb
```

### 2. Run the Streamlit Dashboard
Launch the interactive dashboard locally:
```bash
streamlit run app.py
```
This will automatically open the dashboard in your default web browser at `http://localhost:8501`.

---

## 🖥️ Dashboard Features

- **Interactive Sidebar Filters**
  - Gender
  - School Type
  - Parental Involvement
  - Motivation Level
  - Internet Access
  - Teacher Quality

- **KPI Cards**
  - Filtered Student Count
  - Average Exam Score
  - Average Attendance Rate
  - Average Weekly Study Hours

- **Interactive Visualizations**
  - Exam Score Distribution (Histogram & Outlier Box Overlay)
  - Parental Involvement vs. Exam Score (Bar Chart)
  - Hours Studied vs. Exam Score (Scatter Plot with OLS Trendline)
  - Attendance vs. Exam Score (Scatter Plot with OLS Trendline)
  - Teacher Quality Box Plot
  - Internet Access Box Plot
  - School Type Box Plot
  - Correlation Heatmap
  - Outlier Box Plot

- **Interactive Student Database Explorer**

- **Download Filtered Data as CSV**

---

## 💡 Key Insights
* **Attendance is King**: School attendance shares a **0.58 correlation** with exam scores, representing the single strongest predictor of student outcomes.
* **Hours Studied is Secondary**: Independent study has a **0.45 correlation** with exam scores. Simply sitting with books shows diminishing returns; quality and efficiency of study time are vital.
* **Negligible Environmental Impact**: School Type (Public vs. Private) and student Internet Access show less than **0.8% difference** in mean exam scores, indicating high resource standardization in this district.
* **Self-Reporting Bias**: Median exam scores were **exactly 67.0%** across Low, Medium, and High motivation categories, demonstrating that student self-reported motivation is a poor predictor of grades.

---

## 🚀 Strategic Recommendations
* **Attendance Alert Systems**: Trigger early counselor interventions when student attendance drops below 90% to address the primary performance driver.
* **Study Efficiency Workshops**: Conduct workshops on time management, note-taking, and active recall to optimize student study hours.
* **Support Gifted and Struggling Cohorts**: Deploy extra credit opportunities for high outliers (scores >75) and mandatory remedial tutorials for low outliers (scores <59).
* **Engage Parents**: High parental involvement increases average scores by 1.7%. Run parent-teacher workshops focused on facilitating study spaces at home.

---

## 🔮 Future Improvements
* **Machine Learning Pipeline**: Train classification models (e.g., Random Forest) to predict at-risk students (score <60) before final exams.
* **Feature Engineering**: Combine study hours and tutoring sessions into an "Academic Engagement Index".
* **Deployment**: Deploy the Streamlit app to Streamlit Community Cloud for global public access.

---

## 👨‍💻 Author

**Narappa Gari Nagesh**

B.Tech CSE (Data Science)

- **GitHub**: [Nagesh1705](https://github.com/Nagesh1705)
- **LinkedIn**: [Narappa Gari Nagesh](https://www.linkedin.com/in/narappa-gari-nagesh-726516369/)
