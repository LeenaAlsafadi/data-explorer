from fastapi import FastAPI, UploadFile, File, HTTPException
import pandas as pd
import uuid

# Initialize FastAPI application
app = FastAPI()

# Dictionary to store uploaded datasets in memory
# Key   -> dataset_id (UUID string)
# Value -> pandas DataFrame
datasets = {}


@app.get("/")
def root():
    """
    Root endpoint used to check if the backend is running.
    """
    return {"message": "Backend is running"}


@app.post("/upload")
def upload_csv(file: UploadFile = File(...)):
    """
    Upload a CSV file, validate it, and store it in memory.
    """

    # Validate file extension (must be .csv)
    if not file.filename.endswith(".csv"):
        raise HTTPException(
            status_code=400,
            detail="File must be a CSV"
        )

    # Try to read the uploaded file as a CSV
    try:
        df = pd.read_csv(file.file)
    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Invalid CSV file"
        )

    # Check if the CSV file is empty
    if df.empty:
        raise HTTPException(
            status_code=400,
            detail="CSV is empty"
        )

    # Limit the maximum number of rows to prevent large uploads
    if len(df) > 10000:
        raise HTTPException(
            status_code=400,
            detail="CSV exceeds 10,000 rows"
        )

    # Generate a unique ID for the dataset
    dataset_id = str(uuid.uuid4())

    # Store the dataset in memory
    datasets[dataset_id] = df

    # Return dataset metadata to the client
    return {
        "id": dataset_id,
        "filename": file.filename,
        "rows": len(df),
        "columns": list(df.columns)
    }


@app.get("/datasets/{dataset_id}")
def get_dataset(dataset_id: str, page: int = 1, page_size: int = 10):
    """
    Retrieve paginated data from a stored dataset.
    """

    # Check if the dataset exists
    if dataset_id not in datasets:
        raise HTTPException(
            status_code=404,
            detail="Dataset not found"
        )

    # Get the dataset DataFrame
    df = datasets[dataset_id]

    # Calculate pagination indices
    start = (page - 1) * page_size
    end = start + page_size

    # Return paginated rows as JSON
    return {
        "dataset_id": dataset_id,
        "page": page,
        "page_size": page_size,
        "total_rows": len(df),
        "data": df.iloc[start:end].to_dict(orient="records")
    }