# 🚀 Data Engineering ETL Pipeline Project

## 📌 Overview

This project demonstrates a production-style ETL (Extract, Transform, Load) pipeline built using Python and MySQL.

The pipeline extracts data from a public API, transforms nested JSON into a structured format, and loads it into a relational database using UPSERT to ensure idempotent data processing.

---

## 🏗️ Architecture

```
API → Extract → Transform → Load → MySQL  
                             ↘ Logging + CSV Storage
```

---

## ⚙️ Tech Stack

* Python
* Pandas
* SQLAlchemy
* MySQL
* REST API
* Logging

---

## 🔄 ETL Flow

### 🔹 Extract

* Fetches data from API
* Converts JSON → Pandas DataFrame
* Stores raw data (`data/raw/raw_data.csv`)

### 🔹 Transform

* Cleans and standardizes data
* Flattens nested JSON (address → city, company → name)
* Removes null values and duplicates
* Stores processed data (`data/processed/clean_data.csv`)

### 🔹 Load

* Loads data into MySQL table
* Uses UPSERT (`ON DUPLICATE KEY UPDATE`)
* Ensures idempotent data loading

---

## 📁 Project Structure

```
food-delivery-pipeline/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── etl/
│   ├── extract.py
│   ├── transform.py
│   └── load.py
│
├── db/
│   └── db_config.py
│
├── utils/
│   └── logger.py
│
├── main.py
├── requirements.txt
└── pipeline.log
```

---

## ▶️ How to Run

```bash
pip install -r requirements.txt
python main.py
```

---

## 🧠 Key Features

* Modular ETL architecture (Extract, Transform, Load separation)
* Handles nested JSON data
* Idempotent data loading using UPSERT
* Logging for monitoring pipeline execution
* Stores raw and processed data for traceability

---

## 📊 Sample Output

Data loaded into MySQL with columns:

* id
* name
* email
* city
* company

---

## 🎯 Learnings

* API data extraction using Python
* Data cleaning & transformation using Pandas
* Handling nested JSON structures
* Database operations with SQLAlchemy
* Building production-style ETL pipelines

---

## 🚀 Future Improvements

* Workflow scheduling (Airflow / Cron)
* Docker containerization
* Data validation layer
* Cloud deployment (AWS / GCP)
