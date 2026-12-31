# Plano B: modelo menor que cabe na GPU grátis

## Escolha: Wan2.1 T2V 1.3B + LoRA

Em vez do Open-Sora v2 (11B, não cabe numa T4), o plano grátis usa o
**Wan2.1 T2V 1.3B** (`Wan-AI/Wan2.1-T2V-1.3B-Diffusers`, Apache 2.0) com
um **LoRA** treinado por cima. O resultado vira a variante leve do projeto:
`maxing-prediction-video-1.0-lite`.

Por que ele cabe:
- LoRA rank 16 em 832×480 usa pouco mais de 12 GB de VRAM (batch 4),
  segundo a documentação do SimpleTuner — dentro dos 16 GB da T4 grátis
  do Kaggle/Colab.
- Já existem LoRAs públicos treinados inteiros numa T4 grátis, ex.:
  rank 16, lr 2e-4, fp16 + gradient checkpointing, clipes curtos.
- A T4 **não suporta BF16**: use **FP16** no treino e na inferência.

## Receita de treino (Kaggle, 2× T4, ~30 h/semana)

| Item | Valor inicial |
|---|---|
| Modelo base | `Wan-AI/Wan2.1-T2V-1.3B-Diffusers` |
| Método | LoRA rank 16, alpha 16, módulos `to_q,to_k,to_v,to_out.0` |
| Precisão | FP16 + gradient checkpointing |
| Resolução | 480×832 (vertical) ou 832×480 |
| Frames | 17–49 por clipe (comece com 17–33) |
| Batch | 1–2 (suba só se sobrar VRAM) |
| Learning rate | 1e-4 a 2e-4 |
| Passos | 400–800 para o primeiro teste |
| Ferramenta | SimpleTuner (guia Wan) ou diffusers + PEFT |

## Dataset (a parte que decide a qualidade)

- **30–100 clipes** curtos (2–4 s) que você tem direito de usar.
- Legenda detalhada por clipe: quem é o personagem, a ação, a física
  (ex.: "gatinho laranja pula, gira no ar e pousa nas quatro patas,
  cauda balançando, câmera parada").
- Mesmo personagem/estilo repetido em vários clipes = menos distorção
  e identidade mais preservada.
- Separe 5–10 clipes de teste que **não** entram no treino.

## Roteiro em sessões grátis

1. **Sessão 1 (Kaggle)**: abrir `train/free_gpu_test.ipynb`, conferir a
   GPU, gerar um vídeo com o modelo base puro (baseline) e guardar.
2. **Sessão 2**: subir dataset + legendas, gerar o CSV com
   `train/prepare_dataset.py`, treinar 400–800 passos salvando o LoRA
   (arquivo pequeno, dezenas de MB — cabe nos 20 GB de saída do Kaggle).
3. **Sessão 3**: gerar os mesmos prompts do baseline com o LoRA e
   comparar lado a lado: distorção, física, identidade do personagem.
4. Se melhorar: mais clipes/passos. Se piorar: ajustar lr/legendas
   antes de gastar mais horas.

## Limites honestos

- É um modelo 1.3B: qualidade e física abaixo dos modelos grandes
  (Sora 2, Seedance, Kling, Open-Sora v2). O ganho aqui é ter um modelo
  **seu, treinado de graça**, com o seu estilo/personagens.
- Mãos, rostos, texto na cena e movimento rápido ainda quebram.
- O plano grande (Open-Sora v2 em GPU forte) continua em
  `train/finetune_gpu.sh` para quando houver crédito/orçamento.
