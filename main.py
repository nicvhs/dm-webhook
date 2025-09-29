from fastapi import FastAPI, Request
import uvicorn
import logging

app = FastAPI()

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("dm-webhook")

@app.post("/dm-webhook")
async def receive_data(request: Request):
    try:
        payload = await request.json()
        logger.info(f"Received payload: {payload}")
        return {"status": "success", "message": "Payload received"}
    except Exception as e:
        logger.error(f"Error: {e}")
        return {"status": "error", "message": str(e)}

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000)
