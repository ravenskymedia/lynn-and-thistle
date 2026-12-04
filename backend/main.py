from fastapi import FastAPI

app = FastAPI(title="Website API")


@app.get("/")
async def root():
    return {"message": "Website API is running"}