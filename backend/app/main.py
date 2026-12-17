from fastapi import FastAPI

app = FastAPI(
    title="AI-Driven Bank Loan Analyzer",
    description="Backend API for the Bank Loan Analyzer project",
    version="1.0.0"
)


@app.get("/")
def home():
    return {"message": "Bank Loan Analyzer API is running"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}