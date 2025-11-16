from fastapi import FastAPI
from api.endpoints import router as api_router


app = FastAPI(title="Multilingual Query Handler")
app.include_router(api_router, prefix="/api")


@app.get("/")
async def root():
	return {"message": "Multilingual Query Handler API is up."}