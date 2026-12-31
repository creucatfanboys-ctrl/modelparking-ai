# Dataset sintético — prompts e legendas (60 clipes)

Estilo fixo em todos: gatinho 3D fofo, olhos grandes, pelo macio,
render estilo animação, fundo pastel simples, câmera parada, corpo
inteiro visível, sem texto na cena. Uma ação física simples por clipe.
Legenda = descrição da ação (usar no legendas.txt do treino).

## Lote 1 (gerado)
1. laranja_pula_gira.mp4 | gatinho laranja pula, gira no ar e pousa nas quatro patas, cauda balançando
2. menta_bola.mp4 | gatinho verde-menta corre atrás de uma bola vermelha e para deslizando
3. roxo_escorrega.mp4 | gatinho roxo escorrega numa rampa e cai sentado numa almofada
4. branco_acena.mp4 | gatinho branco e marrom acena com a patinha e pula de alegria
5. laranja_caixa.mp4 | gatinho laranja sobe numa caixa, perde o equilíbrio e cai macio no tapete
6. menta_danca.mp4 | gatinho verde-menta dança girando e bate as patinhas no ritmo

## Próximos lotes (gerar 6 por vez)
- roxo_pula_corda, branco_bola_lã, laranja_corre_circulo, menta_pula_poca,
  roxo_balanca, branco_esconde_caixa, laranja_chuta_bola, menta_sobe_escada,
  roxo_cai_folhas, branco_gira_rabo, laranja_pula_trampolim, menta_escorrega_gelo
- Repetir as ações trocando cor do gatinho, fundo e ângulo de câmera
  até fechar 30–60 clipes. Descartar clipe com distorção (patas extras,
  rosto derretendo) — treinar com defeito ensina defeito.
