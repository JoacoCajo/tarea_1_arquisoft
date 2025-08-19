#Endpoint, servicio que entrega la multiplicacion de dos numeros.

import uvicorn
from fastapi import FastAPI
import logging

app2 = FastAPI()

log = logging.getLogger("app.fastapi2")
log.setLevel(logging.INFO)

@app2.get("/mult")
def mult_page(a:int, b:int):
    log.info(f"La multiplicación es: {a} * {b}")
    return {"resultado": a*b}


if __name__ == "__main__":
    uvicorn.run("main:app2", port = 8001, reload = True)
