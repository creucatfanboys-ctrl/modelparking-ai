#!/usr/bin/env bash
# ModelParking AI — fine-tune do Open-Sora v2 numa máquina com GPU NVIDIA.
# Baseado no guia oficial: hpcaitech/Open-Sora/docs/train.md
#
# Uso:
#   DATA_CSV=/caminho/dataset.csv bash train/finetune_gpu.sh
#   DRY_RUN=1 DATA_CSV=/caminho/dataset.csv bash train/finetune_gpu.sh  # só mostra o comando
#
# Variáveis opcionais:
#   NPROC=8            GPUs no nó (o guia oficial usa 8)
#   CONFIG=configs/diffusion/train/stage1.py
#                      stage1.py (256px) | stage1_i2v.py (256px, texto+imagem)
#                      stage2.py (768px) | demo.py (debug, batch pequeno)
#   LR=1e-5            learning rate
#   WORKDIR=./Open-Sora  onde clonar o Open-Sora oficial
#   CKPT=ckpts/Open_Sora_v2.safetensors
#   RESUME=outputs/...   retomar treino (--load)
set -euo pipefail

DATA_CSV="${DATA_CSV:-}"
NPROC="${NPROC:-8}"
CONFIG="${CONFIG:-configs/diffusion/train/stage1.py}"
LR="${LR:-1e-5}"
WORKDIR="${WORKDIR:-./Open-Sora}"
CKPT="${CKPT:-ckpts/Open_Sora_v2.safetensors}"
RESUME="${RESUME:-}"
DRY_RUN="${DRY_RUN:-0}"

if [ -z "$DATA_CSV" ]; then
  echo "ERRO: defina DATA_CSV com o CSV do dataset (colunas: path,text,num_frames,height,width,aspect_ratio,resolution,fps)." >&2
  echo "Gere esse CSV com: python3 train/prepare_dataset.py --videos PASTA --captions legendas.txt --output dataset.csv" >&2
  exit 1
fi

if [ "$DRY_RUN" != "1" ]; then
  command -v nvidia-smi >/dev/null || { echo "ERRO: nvidia-smi não encontrado. Este script precisa de GPU NVIDIA com CUDA." >&2; exit 1; }
  nvidia-smi --query-gpu=name,memory.total --format=csv
  [ -f "$DATA_CSV" ] || { echo "ERRO: dataset não encontrado: $DATA_CSV" >&2; exit 1; }

  if [ ! -d "$WORKDIR/.git" ]; then
    git clone https://github.com/hpcaitech/Open-Sora "$WORKDIR"
  fi
  cd "$WORKDIR"

  # Dependências extras do guia oficial de treino
  pip install "git+https://github.com/hpcaitech/TensorNVMe.git" pandarallel

  if [ ! -f "$CKPT" ]; then
    echo "Baixando pesos oficiais do Open-Sora v2 (são dezenas de GB)..."
    huggingface-cli download hpcai-tech/Open-Sora-v2 --local-dir ./ckpts
  fi
else
  cd "$WORKDIR" 2>/dev/null || true
fi

CMD=(torchrun --nproc_per_node "$NPROC" --standalone
     scripts/diffusion/train.py "$CONFIG"
     --dataset.data-path "$DATA_CSV"
     --model.from_pretrained "$CKPT"
     --lr "$LR")

if [ -n "$RESUME" ]; then
  CMD+=(--load "$RESUME")
fi

echo "Comando de fine-tune:"
printf '%q ' "${CMD[@]}"; echo

if [ "$DRY_RUN" = "1" ]; then
  echo "(DRY_RUN=1: nada foi executado)"
  exit 0
fi

exec "${CMD[@]}"
