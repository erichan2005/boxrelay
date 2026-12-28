import sys
import time

import uvicorn
from fastapi import FastAPI, HTTPException

SLOW = "slow" in sys.argv
BROKEN = "broken" in sys.argv

app = FastAPI()


@app.post("/webhook")
def webhook(event: dict):
    if SLOW:
        time.sleep(10)
    if BROKEN:
        raise HTTPException(status_code=500)
    print("received:", event)
    return {"ok": True}


if __name__ == "__main__":
    uvicorn.run(app, port=9000)
