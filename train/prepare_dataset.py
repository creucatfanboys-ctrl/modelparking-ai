#!/usr/bin/env python3
"""Gera o CSV de dataset no formato que o Open-Sora espera.

Colunas exigidas pelo guia oficial (hpcaitech/Open-Sora/docs/train.md):
    path,text,num_frames,height,width,aspect_ratio,resolution,fps

Uso:
    python3 train/prepare_dataset.py --videos ./meus_videos \
        --captions legendas.txt --output dataset.csv

O arquivo de legendas tem uma linha por vídeo, no formato:
    nome_do_video.mp4|descrição do que acontece no vídeo

Vídeos sem legenda usam o nome do arquivo como texto (não recomendado:
legendas boas = menos distorção e física mais coerente).
Requer ffprobe (vem com o ffmpeg) para ler frames/resolução/fps.
Use só vídeos que você tem direito de usar para treino.
"""
import argparse
import csv
import json
import subprocess
import sys
from pathlib import Path

VIDEO_EXTS = {".mp4", ".mov", ".mkv", ".webm", ".avi"}


def probe(path: Path) -> dict:
    cmd = [
        "ffprobe", "-v", "error", "-select_streams", "v:0",
        "-show_entries", "stream=width,height,r_frame_rate,nb_frames,duration",
        "-of", "json", str(path),
    ]
    out = subprocess.run(cmd, capture_output=True, text=True)
    if out.returncode != 0:
        raise RuntimeError(f"ffprobe falhou em {path}: {out.stderr.strip()}")
    stream = json.loads(out.stdout)["streams"][0]
    num, den = stream["r_frame_rate"].split("/")
    fps = float(num) / float(den) if float(den) else 0.0
    frames = stream.get("nb_frames")
    if not frames or frames == "N/A":
        frames = int(float(stream.get("duration", 0)) * fps)
    return {
        "width": int(stream["width"]),
        "height": int(stream["height"]),
        "fps": round(fps, 3),
        "num_frames": int(frames),
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--videos", required=True, help="pasta com os vídeos de treino")
    ap.add_argument("--captions", help="arquivo nome.mp4|legenda, uma linha por vídeo")
    ap.add_argument("--output", default="dataset.csv")
    args = ap.parse_args()

    captions = {}
    if args.captions:
        for line in Path(args.captions).read_text(encoding="utf-8").splitlines():
            if "|" in line:
                name, text = line.split("|", 1)
                captions[name.strip()] = text.strip()

    videos = sorted(p for p in Path(args.videos).rglob("*") if p.suffix.lower() in VIDEO_EXTS)
    if not videos:
        print(f"Nenhum vídeo encontrado em {args.videos}", file=sys.stderr)
        return 1

    rows, sem_legenda = [], 0
    for video in videos:
        info = probe(video)
        text = captions.get(video.name, "")
        if not text:
            sem_legenda += 1
            text = video.stem.replace("_", " ").replace("-", " ")
        rows.append({
            "path": str(video),
            "text": text,
            "num_frames": info["num_frames"],
            "height": info["height"],
            "width": info["width"],
            "aspect_ratio": round(info["width"] / info["height"], 4),
            "resolution": f"{info['height']}x{info['width']}",
            "fps": info["fps"],
        })

    fields = ["path", "text", "num_frames", "height", "width", "aspect_ratio", "resolution", "fps"]
    with open(args.output, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

    print(f"{len(rows)} vídeos -> {args.output}")
    if sem_legenda:
        print(f"AVISO: {sem_legenda} vídeo(s) sem legenda de verdade. "
              "Escreva legendas descrevendo ação/física para treinar melhor.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
