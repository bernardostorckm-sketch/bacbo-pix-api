import os
import uuid
import requests
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

MP_ACCESS_TOKEN = os.getenv("MP_ACCESS_TOKEN", "")
VIP_PRICE = 39.90

class PixRequest(BaseModel):
    email: str = "cliente@metodosevenn.com"

@app.get("/")
def health():
    return {"status": "online", "valor_vip": VIP_PRICE}

@app.post("/criar-pix")
def criar_pix(dados: PixRequest):
    if not MP_ACCESS_TOKEN:
        raise HTTPException(status_code=500, detail="MP_ACCESS_TOKEN não configurado no Railway")

    headers = {
        "Authorization": f"Bearer {MP_ACCESS_TOKEN}",
        "Content-Type": "application/json",
        "X-Idempotency-Key": str(uuid.uuid4()),
    }

    payload = {
        "transaction_amount": VIP_PRICE,
        "description": "Acesso VIP Bac Bo (2 Meses) - Metodo Sevenn",
        "payment_method_id": "pix",
        "payer": {
            "email": dados.email,
        },
    }

    resp = requests.post("https://api.mercadopago.com/v1/payments", json=payload, headers=headers, timeout=20)
    if resp.status_code not in (200, 201):
        raise HTTPException(status_code=400, detail=resp.text)

    data = resp.json()
    tx_data = data.get("point_of_interaction", {}).get("transaction_data", {})

    return {
        "payment_id": data.get("id"),
        "status": data.get("status"),
        "valor": VIP_PRICE,
        "qr_code_base64": tx_data.get("qr_code_base64"),
        "pix_copia_cola": tx_data.get("qr_code"),
    }

@app.get("/status-pix/{payment_id}")
def status_pix(payment_id: str):
    if not MP_ACCESS_TOKEN:
        raise HTTPException(status_code=500, detail="MP_ACCESS_TOKEN não configurado no Railway")

    headers = {"Authorization": f"Bearer {MP_ACCESS_TOKEN}"}
    resp = requests.get(f"https://api.mercadopago.com/v1/payments/{payment_id}", headers=headers, timeout=20)
    if resp.status_code != 200:
        raise HTTPException(status_code=400, detail=resp.text)

    data = resp.json()
    return {
        "payment_id": data.get("id"),
        "status": data.get("status"),
        "aprovado": data.get("status") == "approved",
    }
