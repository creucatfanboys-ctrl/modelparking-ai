# ModelParking AI

Gerador de vídeo — modelo `maxing-prediction-video-1.0` (estrutura salva, pronta para conectar).

## Base
- Fine-tune planejado a partir do **Open-Sora** oficial no GitHub: https://github.com/hpcaitech/Open-Sora
- Método planejado: LoRA, com foco em física mais consistente, menos distorção de personagens e preservação da identidade dos personagens de referência.
- Status honesto: **o fine-tune ainda não foi executado**. Ele exige GPU forte (ex.: A100/H100), os pesos oficiais do Open-Sora, um dataset de vídeos com licença de uso e permissão para acessar os arquivos de treino. Não há garantia de superar Sora 2, Seedance ou Kling, nem de ausência total de distorção.

## Arquivos
- `model.json` — registro do modelo salvo e do status.
- `finetune-opensora.yaml` — plano/configuração do fine-tune (não executado).
- `client.py` — cliente da API, pronto para conectar.

## Como conectar depois
Defina no ambiente/cofre seguro (nunca commite a chave):
- `MODELPARKING_BASE_URL` — endereço do serviço
- `MODELPARKING_API_KEY` — chave da API

```bash
python3 client.py
# Modelo salvo: maxing-prediction-video-1.0 (estrutura pronta, aguardando conexao)
```

## Fine-tune na GPU
Veja [`train/README.md`](train/README.md): script `train/finetune_gpu.sh`
pronto para rodar numa máquina com GPU NVIDIA, seguindo o guia oficial do
Open-Sora, e `train/prepare_dataset.py` para gerar o CSV do dataset.
