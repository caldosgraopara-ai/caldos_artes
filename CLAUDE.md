# Caldos Grão-Pará: artes para redes sociais

## Regra principal
Toda arte deve usar o modelo de fundo em `fonte/modelo/modelo.html`
(`?formato=feed` 1080x1350 ou `?formato=stories` 1080x1920). O conteúdo de cada arte fica
num arquivo em `fonte/conteudo/` e entra pelo parâmetro `&conteudo=../conteudo/<arquivo>.html`.
Renderizar com: `node fonte/shot.js "modelo/modelo.html?formato=...&conteudo=..." <saida.jpg> 1080 <altura>`
(rodar de dentro de `fonte/`).

## Marca
- Cores: verde #045648, creme #f4eee7, kraft #c9a77c, vermelho de destaque #a5121f, texto #2c2a28.
- Fontes: Baloo 2 (títulos, 800), Nunito (texto), Montserrat 700 (GRÃO-PARÁ).
- Logo: tigela com vapor + "Caldos" + "GRÃO-PARÁ", em verde (recriado em HTML/SVG no modelo).
- Mockup da sacola: `fonte/sacola.png`.

## Funcionamento
- Segunda a sábado, 19h às 23h no iFood e na 99.
- Loja física / pedidos pelo WhatsApp (91) 98117-6863 até 22h30.
- Fechado: 19/12/2026, 24 e 25/12/2026, 31/12/2026 e 01/01/2027. Volta ao normal em 04/01/2027.

## Publicação
- Artes finais em `posts/AAAA-MM/AAAA-MM-DD-<descricao>.jpg`; link público via
  `https://raw.githubusercontent.com/caldosgraopara-ai/caldos_artes/main/<caminho>`.
- Agendamento no Metricool (marca "caldosgraopara", fuso America/Belem), sempre com aprovação do dono antes.
- Melhores horários (Metricool): 19h–20h todos os dias; segunda também 12h.
