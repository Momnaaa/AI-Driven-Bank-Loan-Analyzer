from fastapi import FastAPI
from backend.app.api.auth import router as auth_router
from backend.app.api.roles import router as roles_router
from backend.app.api.staff import router as staff_router

app = FastAPI(
    title="AI-Driven Bank Loan Analyzer",
    description="Backend API for the Bank Loan Analyzer project",
    version="1.0.0"
)

app.include_router(auth_router)
app.include_router(roles_router)
app.include_router(staff_router)


@app.get("/")
def home():
    return {"message": "Bank Loan Analyzer API is running"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}