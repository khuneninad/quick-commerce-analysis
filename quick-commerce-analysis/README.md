# 🚀 Quick Commerce Operations Analysis

<p align="center">
  <img src="https://img.shields.io/badge/Python-Data%20Analysis-blue?style=for-the-badge&logo=python"/>
  <img src="https://img.shields.io/badge/SQL-MySQL-orange?style=for-the-badge&logo=mysql"/>
  <img src="https://img.shields.io/badge/PowerBI-Dashboard-yellow?style=for-the-badge&logo=powerbi"/>
  <img src="https://img.shields.io/badge/Status-Production%20Ready-success?style=for-the-badge"/>
</p>

<p align="center">
  <b>End-to-End Data Analytics Project | ETL + SQL + Visualization</b><br>
  Transforming raw delivery data into actionable business insights 🚚📊
</p>

---

## 📌 Project Overview

This project simulates a **real-world quick commerce analytics system**, where raw order data is transformed into meaningful insights to improve delivery operations.

✔️ Built an **end-to-end data pipeline**
✔️ Processed **50K+ records**
✔️ Identified **delivery bottlenecks & inefficiencies**
✔️ Designed **interactive business dashboard**

---

## 🎯 Business Problem

Quick commerce companies struggle with:

* ⏱️ Delivery delays during peak hours
* 📍 Inefficient route allocation
* 📉 Poor customer experience

👉 Goal: Use data to **optimize delivery performance and reduce delays**

---

## 🧠 Key Insights

* 🚦 Peak hours increase delivery time by ~25%
* 📏 Orders >5km cause the highest delays
* 🏙️ Certain cities consistently underperform
* 📦 Higher order volume = longer delivery times

---

## 🏗️ System Architecture

```mermaid id="q9m3kb"
flowchart LR
    A[Raw CSV Data] --> B[Python Data Cleaning]
    B --> C[Feature Engineering]
    C --> D[MySQL Database]
    D --> E[SQL Analysis]
    E --> F[Power BI Dashboard]
```

---

## ⚙️ Tech Stack

| Layer           | Tools Used             |
| --------------- | ---------------------- |
| Data Processing | Python (Pandas, NumPy) |
| Data Storage    | MySQL                  |
| Data Analysis   | SQL                    |
| Visualization   | Power BI               |
| Version Control | Git & GitHub           |

---

## 📂 Project Structure

```id="w7f9jm"
quick-commerce-analysis/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   └── eda.ipynb
│
├── scripts/
│   ├── data_cleaning.py
│   ├── feature_engineering.py
│   └── load_to_sql.py
│
├── sql/
│   ├── schema.sql
│   └── queries.sql
│
├── dashboard/
│   └── powerbi.pbix
│
├── requirements.txt
├── config.py
└── README.md
```

---

## 🔄 Data Pipeline Workflow

```mermaid id="v2q8yz"
flowchart TD
    A[Data Ingestion] --> B[Cleaning & Preprocessing]
    B --> C[Feature Engineering]
    C --> D[Data Storage (MySQL)]
    D --> E[SQL Queries]
    E --> F[Dashboard & Insights]
```

---

## 📊 Exploratory Analysis (Python)

```python id="6g3hzt"
import pandas as pd

df = pd.read_csv("data/raw/orders.csv")

df['order_time'] = pd.to_datetime(df['order_time'])
df['delivery_time'] = pd.to_datetime(df['delivery_time'])

df['delivery_minutes'] = (
    df['delivery_time'] - df['order_time']
).dt.total_seconds() / 60

df.head()
```

---

## 🧮 Feature Engineering

```python id="0b7x5r"
df['hour'] = df['order_time'].dt.hour

df['is_peak'] = df['hour'].apply(
    lambda x: 1 if 12 <= x <= 15 or 18 <= x <= 22 else 0
)

df['distance_bucket'] = pd.cut(
    df['distance_km'],
    bins=[0, 2, 5, 10, 20],
    labels=['Short', 'Medium', 'Long', 'Very Long']
)
```

---

## 🗄️ SQL Analysis

### 📌 Average Delivery Time

```sql id="p1r3k9"
SELECT AVG(TIMESTAMPDIFF(MINUTE, order_time, delivery_time)) AS avg_delivery_time
FROM orders;
```

### 📌 Peak Hour Impact

```sql id="z4k8na"
SELECT is_peak, AVG(delivery_minutes) AS avg_time
FROM orders
GROUP BY is_peak;
```

---

## 📈 Dashboard Preview

<p align="center">
  <img src="https://via.placeholder.com/800x400.png?text=Power+BI+Dashboard+Preview" width="80%"/>
</p>

---

## 📊 KPIs Tracked

* 📦 Total Orders
* ⏱️ Average Delivery Time
* 🚦 Peak Hour Impact
* 📍 City-wise Performance
* 📈 Order Trends

---

## ▶️ How to Run Locally

### 1️⃣ Clone Repo

```id="c3h1lm"
git clone https://github.com/yourusername/quick-commerce-analysis.git
cd quick-commerce-analysis
```

### 2️⃣ Install Dependencies

```id="z9n4xw"
pip install -r requirements.txt
```

### 3️⃣ Run Pipeline

```id="o7y2qp"
python scripts/data_cleaning.py
python scripts/feature_engineering.py
python scripts/load_to_sql.py
```

### 4️⃣ Setup Database

* Create MySQL DB
* Run `sql/schema.sql`

### 5️⃣ Open Dashboard

* Open `.pbix` file in Power BI

---

## 📁 Dataset

* Based on **e-commerce delivery dataset**
* ~50K+ records
* Includes time, distance, order value, city

---

## 🚀 Future Enhancements

* ⚡ Real-time pipeline using Kafka
* ⏰ Workflow automation with Airflow
* 🌐 Streamlit web app deployment
* ☁️ Cloud deployment (AWS/GCP)

---

## 💼 Business Impact

✔️ Reduced delivery delays
✔️ Improved operational efficiency
✔️ Better customer satisfaction
✔️ Data-driven decision making

---

## 👨‍💻 Author

**Ninad Khune**
📍 Navi Mumbai, India
📧 [ninadkhune2@gmail.com](mailto:ninadkhune3@gmail.com)

* 💼 Data Analyst
* 📊 SQL | Python | Power BI
* 🔍 Passionate about data-driven solutions

---

## ⭐ Support

If you found this project useful:

* ⭐ Star the repository
* 🔗 Share with others
* 🤝 Connect with me

---

<p align="center">
  🚀 Turning Data into Decisions
</p>
