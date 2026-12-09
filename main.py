import os
from urllib.parse import urlparse
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

app = FastAPI(title="Kick Clipper API", version="0.1.0")

# Depois de publicar, substitua "*" pelos domínios exatos do frontend Replit.
allowed_origins = os.getenv("ALLOWED_ORIGINS", "*").split(",")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[origin.strip() for origin in allowed_origins],
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)

class ClipRequest(BaseModel):
    live_url: str = Field(..., min_length=8, max_length=500)

@app.get("/")
def root():
    return {
        "service": "Kick Clipper API",
        "status": "online",
        "message": "API do servidor. A interface será criada separadamente no Replit."
    }

@app.get("/health")
def health():
    return {"ok": True}

@app.post("/api/jobs")
def create_job(request: ClipRequest):
    parsed = urlparse(request.live_url.strip())
    host = (parsed.hostname or "").lower()
    if parsed.scheme not in ("http", "https") or not (
        host == "kick.com" or host.endswith(".kick.com")
    ):
        raise HTTPException(status_code=400, detail="Envie um link válido de kick.com.")

    # Não fingir que a captura já está pronta: integração com uma fonte de vídeo
    # permitida/compatível e o worker de clipping serão adicionados na próxima etapa.
    raise HTTPException(
        status_code=501,
        detail=(
            "O recebimento e a validação do link estão configurados, mas a captura "
            "e a análise da transmissão ainda precisam ser integradas. "
            "Este servidor é a base da API, não gera cortes ainda."
        ),
    )
