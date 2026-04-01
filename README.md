# Iris Classification with BentoML

This project demonstrates how to train a scikit-learn model on the Iris dataset and deploy it as a high-performance REST API using BentoML 1.4+.

## Project Structure

```text
BentoML/
├── .gitignore          # Files to ignore in Git
├── bentofile.yaml      # BentoML build configuration
├── pyproject.toml      # Poetry project dependencies
├── poetry.lock         # Locked versions for reproducible environments
├── service.py          # BentoML service definition (class-based API)
├── train.py           # Script to train and save the model
└── README.md           # Project documentation
```

## Getting Started

### 1. Prerequisites

Ensure you have Poetry and Python 3.13+ installed. Then install the project dependencies:

```bash
poetry install
```

### 2. Train the Model

The `train.py` script trains a `RandomForestClassifier` on the Iris dataset and saves the model to the local BentoML model store.

```bash
poetry run python train.py
```

### 3. Serve the API

Start the BentoML server in development mode (with hot reloading enabled):

```bash
poetry run bentoml serve service:IrisService --reload
```

The API will be available at `http://localhost:3000`. You can visit this URL in your browser to access the interactive Swagger UI.

### 4. Build and Package

To create a production-ready "Bento" (a versioned, self-contained deployment package):

```bash
poetry run bentoml build
```

## API Usage

You can test the prediction endpoint using `curl` or any HTTP client.

### Request Body Format
The service expects a JSON object mapping the input argument `data` to a list of iris features:

```json
{
  "data": [[5.1, 3.5, 1.4, 0.2]]
}
```

### Example Test (PowerShell)
```powershell
Invoke-RestMethod -Method Post -Uri "http://localhost:3000/predict" -ContentType "application/json" -Body '{"data": [[5.1, 3.5, 1.4, 0.2]]}'
```

### Example Test (Bash / curl)
```bash
curl -X POST -H "Content-Type: application/json" -d "{\"data\": [[5.1, 3.5, 1.4, 0.2]]}" http://localhost:3000/predict
```

## Model Information

- **Algorithm**: Random Forest Classifier
- **Dataset**: Iris (4 features: sepal length, sepal width, petal length, petal width)
- **Framework**: scikit-learn
