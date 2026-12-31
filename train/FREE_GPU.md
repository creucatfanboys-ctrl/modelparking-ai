# GPU de graça: o que dá (e o que não dá) para fazer

Resumo honesto, conferido em dezembro de 2026. Limites mudam; confirme na
página de cada serviço antes de contar com eles.

## Opções gratuitas

| Serviço | GPU grátis | Limite | Serve para |
|---|---|---|---|
| **Kaggle** | 2× T4 (16 GB cada) | ~30 h/semana, sessões de até 12 h, 20 GB de saída salva | Melhor opção grátis para testar pipeline e treinar modelos pequenos |
| **Google Colab** | 1× T4 (16 GB), sem garantia | Limites não publicados, sessões de até 12 h | Testes rápidos, integração com Drive |
| **Hugging Face ZeroGPU** | Fatia de RTX PRO 6000 (48 GB) | ~5 min/dia em conta grátis | Demo/inferência, **não** treino |
| **Modal** | T4 até H100 | US$ 30/mês de crédito, exige cartão cadastrado | Poucas horas numa GPU grande de verdade |

## A verdade sobre o Open-Sora v2

O Open-Sora v2 tem **11 bilhões de parâmetros**; só os pesos passam de
20 GB. Numa T4 de 16 GB ele **não cabe** para treinar — nem com batch 1.
O guia oficial usa 8 GPUs e batches medidos em H200 de 140 GB.

Então, com GPU grátis você consegue:
- ✅ Validar o pipeline (clonar, instalar, preparar dataset, dry-run)
- ✅ Preparar e conferir o dataset (legendas, CSV)
- ✅ Treinar/fazer LoRA de modelos de vídeo **menores**
- ❌ Fine-tune completo do Open-Sora v2

## Caminho recomendado sem gastar

1. **Kaggle** (2× T4, ~30 h/semana): rode o notebook
   `train/free_gpu_test.ipynb` para validar tudo e preparar o dataset.
2. Quando o dataset estiver pronto e o pipeline validado, use os
   **US$ 30/mês do Modal** (ou outro crédito) para algumas horas de
   A100/H100 e rode `train/finetune_gpu.sh` de verdade, começando em
   256px (`stage1.py`) com poucos passos para medir custo por passo.
3. Só aumente o treino se as amostras melhorarem de verdade.
