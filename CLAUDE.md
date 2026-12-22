# Caldos Grão-Pará: artes para redes sociais

## Regra principal
Toda arte deve usar o modelo de fundo em `fonte/modelo/modelo.html`
(`?formato=feed` 1080x1350 ou `?formato=stories` 1080x1920). O conteúdo de cada arte fica
num arquivo em `fonte/conteudo/` e entra pelo parâmetro `&conteudo=../conteudo/<arquivo>.html`.
Renderizar com: `node fonte/shot.js "modelo/modelo.html?formato=...&conteudo=..." <saida.jpg> 1080 <altura>`
(rodar de dentro de `fonte/`).

## Marca
- Fundo (pedido do dono, baseado no post "Sabor que abraça"): degradê amarelo-dourado no canto superior esquerdo
  clareando para off-white, com uma tigela com vapor grande em dourado bem claro como marca d'água; rodapé com seta fina,
  @caldosgraopara e horários. Não trocar esse fundo sem o dono pedir.
- Cores: verde dos textos #1e4f45, verde do logo #045648, dourado da marca d'água #eed27e, vermelho de destaque #a5121f.
- Fontes: Cormorant Garamond (títulos em caixa alta e textos, itálico para frases de apoio), Montserrat (rodapé e etiquetas),
  Baloo 2 800 + Montserrat 700 só no logo.
- Logo oficial: `fonte/logo.png` (verde #045648, fundo transparente, extraído do arquivo enviado pelo dono). Usar sempre esse.
- Logo para fundo escuro: `fonte/logo-escuro.png` ("Caldos" branco, "GRÃO-PARÁ" dourado #f9be4e, fundo preto).
- Mockup da sacola: `fonte/sacola.png`.

## Vídeos (Reels)
- Textos dos vídeos usam a fonte da logo (pedido do dono): `fonte/video/texto-logo.html` (gerar PNG com `node video/png.js "video/texto-logo.html?t=<chave>" <saida.png>`).
  Títulos e frases em Baloo 2 800/700 inclinada (skewX -9deg), em branco com destaque dourado #f9be4e; etiquetas em Montserrat 700 espaçada, dourado.
- Final padrão: escurecer aos poucos até o preto e então aparecer `fonte/logo-escuro.png` sobre fundo preto.
- Câmera lenta só com interpolação de movimento (minterpolate), nunca repetindo quadros; sem zoom em imagem parada (fica travado).

## Funcionamento
- Segunda a sábado, 19h às 23h no iFood e na 99.
- Loja física / pedidos pelo WhatsApp (91) 98117-6863 até 22h30.
- Fechado: 19/12/2026, 24 e 25/12/2026, 31/12/2026 e 01/01/2027. Volta ao normal em 04/01/2027.

## Publicação
- Artes finais em `posts/AAAA-MM/AAAA-MM-DD-<descricao>.jpg`; link público via
  `https://raw.githubusercontent.com/caldosgraopara-ai/caldos_artes/main/<caminho>`.
- Agendamento no Metricool (marca "caldosgraopara", fuso America/Belem), sempre com aprovação do dono antes.
- Melhores horários (Metricool): 19h–20h todos os dias; segunda também 12h.
