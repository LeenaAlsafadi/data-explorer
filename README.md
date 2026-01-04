# Data Explorer API

This project is a backend API built using FastAPI.
It allows users to upload CSV files, explore their data, and export them again as CSV.

## Features
- Upload CSV files
- Validate CSV content
- View dataset with pagination
- Export dataset as CSV
- Interactive API documentation using Swagger

## Technologies Used
- Python
- FastAPI
- Pandas
- Uvicorn

## How to Run the Project

1. Create a virtual environment (optional):
python3 -m venv venv
source venv/bin/activate

2. Install dependencies:
pip install fastapi uvicorn pandas

3. Run the server:
uvicorn main:app --reload

## API Documentation
Open the following URL in your browser:
http://127.0.0.1:8000/docs

## API Endpoints
- GET / → Check if backend is running
- POST /upload → Upload a CSV file
- GET /datasets/{dataset_id} → View dataset with pagination
- GET /export/{dataset_id} → Download dataset as CSV

## Notes
- Data is stored in memory
- Restarting the server will clear all datasets

## Author
Data Explorer API Project