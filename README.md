# Python ETL Pipeline (PostgreSQL)

This is a simple modular ETL (Extract, Transform, Load) pipeline built using **Python** and **PostgreSQL**.  
It demonstrates how to structure a small yet scalable ETL workflow in a real-world setup.

---

## 🧩 Project Structure

```
etl_project_postgres/
├── extract.py          # Extract data from CSV or other sources
├── transform.py        # Clean and validate data
├── load.py             # Load data into PostgreSQL using SQLAlchemy
├── main.py             # Pipeline entry point
└── sales_data.csv      # Sample dataset
```

---

## ⚙️ Setup Instructions

### 1️⃣ Create a PostgreSQL Database
You can create a new database using DBeaver, pgAdmin, or the psql CLI:

```sql
CREATE DATABASE etl_demo;

CREATE TABLE sales (
    id INT,
    date DATE,
    customer VARCHAR(50),
    amount FLOAT
);
```

### 2️⃣ Create a Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate
```

### 3️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

### 4️⃣ Update Database Credentials
Open `main.py` and update this section with your PostgreSQL credentials:
```python
db_config = {
    "user": "postgres",
    "password": "your_password",
    "host": "localhost",
    "port": 5432,
    "database": "etl_demo"
}
```

### 5️⃣ Run the Pipeline
```bash
python main.py
```

You should see logs showing data extraction, transformation, and successful loading into PostgreSQL.

---

## 🧠 Pipeline Flow
1. **Extract** – Reads data from `sales_data.csv`
2. **Transform** – Cleans and validates records (fixes dates, removes nulls)
3. **Load** – Inserts data into the PostgreSQL `sales` table

---

## 🧾 Requirements
See `requirements.txt` for Python library dependencies.

---

## 📚 Future Enhancements
- Add API extraction (via `requests`)
- Add retry logic and error handling
- Parameterize source file paths and table names
- Schedule via Airflow or cron for automation
