from fastapi import FastAPI
from app.api.files import router as files_router
from dotenv import load_dotenv
load_dotenv()

app = FastAPI(title="Project Cortex API")

app.include_router(files_router)

@app.get("/")
def root():
    return {"status": "alive"}