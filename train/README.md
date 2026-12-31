# Fine-tune do ModelParking na GPU

Script pronto para rodar o fine-tune do **Open-Sora v2** (modelo base do
`maxing-prediction-video-1.0`) numa máquina com GPU NVIDIA, seguindo o guia
oficial: https://github.com/hpcaitech/Open-Sora/blob/main/docs/train.md

## O que você precisa (seja realista)

- **GPU NVIDIA forte.** O guia oficial treina com **8 GPUs** e os tamanhos de
  batch das configs foram medidos em **H200 (140 GB)**. Uma GPU só, menor,
  pode dar falta de memória (OOM) — nesse caso use `CONFIG=configs/diffusion/train/demo.py`
  só para testar o pipeline, ou alugue uma máquina maior na nuvem.
- **Disco**: os pesos do Open-Sora v2 são dezenas de GB, fora o dataset.
- **Dataset de vídeos com licença de uso**, com legendas descrevendo a ação.
  É o dataset que ensina física consistente e menos distorção — sem vídeos
  bons e legendas boas, o fine-tune não melhora o modelo.
- **Tempo e custo**: treino de vídeo é caro. Comece pequeno (256px,
  `stage1.py`), confira amostras, e só depois pense em 768px (`stage2.py`).

## Passo a passo

1. Prepare o CSV do dataset:

```bash
python3 train/prepare_dataset.py --videos ./meus_videos \
    --captions legendas.txt --output dataset.csv
```

`legendas.txt`: uma linha por vídeo, `nome.mp4|descrição da ação e da física`.

2. Confira o comando sem executar nada:

```bash
DRY_RUN=1 DATA_CSV=$PWD/dataset.csv bash train/finetune_gpu.sh
```

3. Rode o fine-tune de verdade (na máquina com GPU):

```bash
DATA_CSV=$PWD/dataset.csv NPROC=8 bash train/finetune_gpu.sh
```

O script clona o Open-Sora oficial, instala as dependências extras do guia
(TensorNVMe, pandarallel), baixa os pesos `hpcai-tech/Open-Sora-v2` e lança:

```bash
torchrun --nproc_per_node 8 scripts/diffusion/train.py \
  configs/diffusion/train/stage1.py \
  --dataset.data-path dataset.csv \
  --model.from_pretrained ckpts/Open_Sora_v2.safetensors --lr 1e-5
```

Opções úteis: `CONFIG=configs/diffusion/train/stage1_i2v.py` (treina também
imagem→vídeo, ajuda a preservar personagem), `LR=`, `RESUME=outputs/...`
para retomar um treino interrompido.

## Depois do treino

Teste o checkpoint gerado com a inferência oficial e compare com o modelo
base usando os mesmos prompts. Só promova o resultado a
`maxing-prediction-video-1.0` se ele realmente distorcer menos — sem
promessa de superar Sora 2, Seedance ou Kling.
