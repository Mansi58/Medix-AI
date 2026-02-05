
from fastapi import FastAPI
from app.routers import clinical

app = FastAPI(title="Medix AI")
app.include_router(clinical.router, prefix="/clinical")
