📌 CSV → JSON Data Mapping & Validation Tool

A lightweight Python tool that converts CSV files into JSON format with customizable field mapping and validation. Designed to simulate real EDI-style data transformation used in Programmer Analyst roles.

🚀 Features

✔ Convert CSV → JSON
✔ Map CSV columns to custom JSON fields
✔ Validate required fields
✔ Generate error reports
✔ Completely configurable through a simple mapping JSON
✔ No external libraries — uses Python standard library only

📁 Project Structure
csv-json-mapper/
│── mapper.py
│── orders.csv
│── mapping.json
│── output.json         (generated after run)
└── README.md

🧩 How It Works

orders.csv contains raw data

mapping.json defines how CSV columns map to JSON keys

mapper.py transforms CSV → JSON

Missing required fields are added into an errors section

🔧 Setup & Run Instructions

1️⃣ Install Python

Make sure Python is installed:

python --version

2️⃣ Run the script

Inside the project folder:

python mapper.py


or

py mapper.py

📝 Sample Input Files

orders.csv

order_id,customer,amount,date

1001,Alice,250,2025-10-01

1002,Bob,,2025-10-02

1003,Charlie,125,2025-10-03

mapping.json

{
  "order_id": "id",
  "customer": "customer_name",
  "amount": "total",
  "date": "order_date"
}

📤 Sample Output (output.json)

{
  "data": [
    {"id": "1001", "customer_name": "Alice", "total": "250", "order_date": "2025-10-01"},
    {"id": "1002", "customer_name": "Bob", "total": "", "order_date": "2025-10-02"},
    {"id": "1003", "customer_name": "Charlie", "total": "125", "order_date": "2025-10-03"}
  ],
  
  "errors": [
    {
      "row": 3,
      "errors": ["Missing required field: amount"],
      "data": {
        "order_id": "1002",
        "customer": "Bob",
        "amount": "",
        "date": "2025-10-02"
      }
    }
  ]
}
