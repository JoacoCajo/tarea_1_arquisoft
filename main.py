#Endpoint, servicio que entrega la suma de dos numeros.
import uvicorn
from fastapi import FastAPI
import logging

app = FastAPI()

log = logging.getLogger("app.fastapi1")
log.setLevel(logging.INFO)

@app.get("/sum")
def sum_page(a:int, b: int):
    log.info(f"La suma es: {a} + {b}")
    return{"resultado":a + b}



if __name__ == "__main__":
    uvicorn.run("main:app", port = 8000, reload = True)
