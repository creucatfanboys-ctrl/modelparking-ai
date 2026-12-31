# Treinar no Kaggle grátis — passo a passo

Você vai treinar o LoRA dos gatinhos (Wan2.1 1.3B) numa T4 grátis.
Tempo estimado: a instalação + download do modelo leva um tempo, e o
treino de ~600 passos pode levar algumas horas. A sessão do Kaggle
dura até 12 h e a cota é de ~30 h de GPU por semana.

## 1. Conta e verificação
1. Crie a conta em kaggle.com (pode entrar com o Google).
2. Verifique o celular em Settings → Phone Verification.
   Sem isso, o Kaggle não libera GPU nem internet no notebook.

## 2. Suba o dataset
1. Baixe o `dataset-gatinhos-lotes1-2.zip` que a Créu Cat te mandou.
2. No Kaggle: **Datasets → New Dataset**, envie o zip,
   nomeie `gatinhos-dataset` e crie (pode deixar privado).

## 3. Crie o notebook
1. **Code → New Notebook**.
2. Menu **File → Import Notebook** e envie o arquivo
   `train/kaggle_wan_lora.ipynb` deste repositório
   (ou baixe o arquivo que a Créu Cat anexou no chat).
3. No painel da direita:
   - **Accelerator: GPU T4 x2**
   - **Internet: On**
4. Em **Add Input**, adicione o dataset `gatinhos-dataset`.

## 4. Rode
1. Clique em **Run All** (ou rode célula por célula na primeira vez).
2. Acompanhe: primeiro ele confere a GPU, prepara as legendas,
   instala o SimpleTuner, baixa o Wan2.1 1.3B e treina.
3. Se der erro de memória (OOM): na célula de config, baixe
   `train_batch_size` para 1 (já é o padrão) e `num_frames` para 33.
4. Não feche a aba por muito tempo sem salvar: use
   **Save Version → Save & Run All** para rodar em segundo plano.

## 5. Baixe o resultado
No fim, a última célula gera `maxing-lite-lora.zip` em `/kaggle/working`.
Baixe esse arquivo: dentro está o LoRA treinado
(`maxing-prediction-video-1.0-lite`). Guarde bem e manda pra Créu Cat
conferir/testar com você.

## Problemas comuns
- **"GPU quota exceeded"**: você usou as ~30 h da semana; espera resetar.
- **Sessão caiu**: rode de novo; o treino retoma do último checkpoint
  salvo na sessão (se a sessão morreu, recomeça — por isso Save & Run All).
- **Vídeo de validação feio**: normal no começo; compare o passo 200,
  400 e 600 antes de julgar.
