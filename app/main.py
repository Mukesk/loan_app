from fastapi import FastAPI
from app.controllers.loan_controller import router
from app.middleware.cors_middleware import add_cors_middleware
app = FastAPI(title="Loan Application API")
add_cors_middleware(app)
app.include_router(router)