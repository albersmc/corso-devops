import logging, os
from flask import Flask

logging.basicConfig(
    level=os.getenv("LOG_LEVEL", "INFO"),
    filename=os.getenv("LOG_FILE"),
    format="%(asctime)s %(levelname)s %(message)s")
SALUTO = os.getenv("SALUTO", "Ciao dal container")
app = Flask(__name__)

@app.get("/")
def home():
    logging.info("richiesta alla home")
    return SALUTO

@app.get("/salute")
def salute():
    return {"stato": "ok"}
