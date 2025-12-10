"""SAHOOL AI-NDVI Engine v6.8.4"""
from fastapi import FastAPI
import uvicorn

app = FastAPI(title="SAHOOL NDVI", version="6.8.4")

@app.get("/health")
async def health():
    return {"status": "healthy", "version": "6.8.4"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=3000)
