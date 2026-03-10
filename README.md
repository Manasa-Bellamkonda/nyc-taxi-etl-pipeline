# NYC Taxi ETL Pipeline

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Processing-green)
![SQLite](https://img.shields.io/badge/Database-SQLite-orange)
![ETL](https://img.shields.io/badge/Pipeline-ETL-purple)

## Overview
This project implements an **ETL (Extract, Transform, Load) pipeline** using the NYC Taxi Trip dataset.  
The pipeline extracts raw taxi trip data from Parquet files, performs data cleaning and transformation, and loads the processed data into a SQLite database for structured storage and analysis.

This project demonstrates core **data engineering concepts**, including data ingestion, transformation, and database loading.

---

## Dataset

The project uses the **NYC Taxi Trip Records (Yellow Taxi)** dataset.

The dataset contains information such as:

- Pickup and drop-off timestamps
- Passenger count
- Trip distance
- Fare amount
- Pickup and drop-off locations

The raw dataset is stored in **Parquet format**, which allows efficient storage and fast data processing.

---

## Data

The raw dataset is not included in this repository due to size constraints.

Download the NYC Taxi dataset from:  
https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page

After downloading, place the parquet files inside:
`data/raw/`

---

## ETL Pipeline

### 1. Extract
Raw taxi trip data is read from parquet files located in the `data/raw/` directory.

### 2. Transform
Data cleaning and transformation steps include:

- Handling missing or invalid values
- Converting timestamp columns to proper datetime format
- Removing invalid or inconsistent trip records
- Preparing the dataset for structured storage

### 3. Load
The cleaned dataset is loaded into a **SQLite database** (`nyc_taxi.db`) for persistent storage and querying.

---
## Pipeline Architecture

The ETL pipeline processes NYC Taxi trip data through three main stages:

1. **Extract** – Raw taxi trip data is read from parquet files stored in `data/raw/`.
2. **Transform** – The script `transform_data.py` cleans and prepares the data.
3. **Load** – The script `load_to_sqlite.py` loads the processed data into a SQLite database.

### Data Flow

```
data/raw/*.parquet
        │
        ▼
transform_data.py
(clean and prepare data)
        │
        ▼
data/processed/*.parquet
        │
        ▼
load_to_sqlite.py
(load data into database)
        │
        ▼
database/nyc_taxi.db
```

## Project Structure

```
NYC_TAXI_ETL
│
├── data
│   ├── raw/                # Raw NYC taxi parquet files
│   └── processed/          # Cleaned and transformed data
│
├── scripts
│   ├── etl_pipeline.py     # Main ETL pipeline execution
│   ├── transform_data.py   # Data cleaning and transformation
│   └── load_to_sqlite.py   # Load processed data into SQLite
│
├── database
│   └── nyc_taxi.db         # SQLite database
│
├── requirements.txt        # Project dependencies
├── README.md               # Project documentation
└── .gitignore              # Files ignored by Git
```

## Technologies Used

- **Python**
- **Pandas**
- **PyArrow**
- **SQLite**

These tools enable efficient data processing, transformation, and storage.

---

## Installation

Clone the repository:

```
git clone https://github.com/yourusername/nyc-taxi-etl-pipeline.git
```

Navigate to the project directory:

```
cd nyc-taxi-etl-pipeline
```

Install dependencies:

```
pip install -r requirements.txt
```

---

## Running the Pipeline

Execute the ETL pipeline using the following command:
```
python scripts/etl_pipeline.py
```

This will:

1. Extract raw taxi trip data  
2. Transform and clean the dataset  
3. Load the processed data into the SQLite database  

---

## Future Improvements

Potential enhancements for the pipeline include:

- Automating pipeline scheduling using tools such as Airflow or Cron
- Adding data validation and quality checks
- Integrating cloud storage solutions
- Building dashboards for analysis and visualization
