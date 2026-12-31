"""Cliente ModelParking AI (estrutura pronta para conectar).

Uso futuro: defina MODELPARKING_API_KEY e MODELPARKING_BASE_URL
no ambiente/cofre seguro. Nenhuma chave fica salva neste arquivo.
"""
import os
import json
import urllib.request

MODEL = "maxing-prediction-video-1.0"


def generate_video(prompt: str, duration_seconds: int = 5, aspect_ratio: str = "16:9") -> dict:
    base_url = os.environ.get("MODELPARKING_BASE_URL")
    api_key = os.environ.get("MODELPARKING_API_KEY")
    if not base_url or not api_key:
        raise RuntimeError(
            "ModelParking ainda nao conectado: falta MODELPARKING_BASE_URL "
            "e/ou MODELPARKING_API_KEY no cofre seguro."
        )
    payload = json.dumps({
        "model": MODEL,
        "prompt": prompt,
        "duration_seconds": duration_seconds,
        "aspect_ratio": aspect_ratio,
    }).encode()
    req = urllib.request.Request(
        base_url.rstrip("/") + "/v1/videos/generations",
        data=payload,
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=120) as resp:
        return json.loads(resp.read().decode())


if __name__ == "__main__":
    print(f"Modelo salvo: {MODEL} (estrutura pronta, aguardando conexao)")
