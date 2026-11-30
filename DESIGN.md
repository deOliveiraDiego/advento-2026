---
name: Advento 2026 · página diária
description: A liturgia do dia do Guia de Oração do Advento, como uma página do próprio guia.
colors:
  papel: "#FFFFFF"
  tinta: "#281A39"
  tinta-suave: "#584C6E"
  violeta-guia: "#3F3B8C"
  violeta-luz: "#4D49A3"
  violeta-titulo: "#4A45A0"
  violeta-noite: "#211E52"
  pessego: "#FAD5A6"
  pessego-claro: "#FFE2BD"
  creme: "#FFFCE6"
  lavanda: "#C9C8E1"
  lavanda-clara: "#EFEEF7"
  fio: "#DDDCEC"
  futuro: "#736A8C"
typography:
  display:
    fontFamily: "Plus Jakarta Sans, system-ui, sans-serif"
    fontSize: "clamp(40px, 11vw, 64px)"
    fontWeight: 600
    lineHeight: 0.98
    letterSpacing: "-0.04em"
  headline:
    fontFamily: "Plus Jakarta Sans, sans-serif"
    fontSize: "26px"
    fontWeight: 600
    lineHeight: 1.1
    letterSpacing: "-0.03em"
  title:
    fontFamily: "Plus Jakarta Sans, sans-serif"
    fontSize: "15px"
    fontWeight: 600
    lineHeight: 1.3
    letterSpacing: "-0.01em"
  body:
    fontFamily: "Plus Jakarta Sans, system-ui, sans-serif"
    fontSize: "16px"
    fontWeight: 500
    lineHeight: 1.55
  scripture:
    fontFamily: "Instrument Serif, Georgia, serif"
    fontSize: "21px"
    fontWeight: 400
    lineHeight: 1.45
  label:
    fontFamily: "Plus Jakarta Sans, sans-serif"
    fontSize: "14px"
    fontWeight: 600
    lineHeight: 1
  signature:
    fontFamily: "Libre Caslon Condensed, Georgia, serif"
    fontSize: "26px"
    fontWeight: 700
    lineHeight: 1
    letterSpacing: "0.02em"
rounded:
  midia: "12px"
  lamina-compacta: "14px"
  lamina: "18px"
  pill: "999px"
  circulo: "50%"
spacing:
  fio: "4px"
  sm: "10px"
  md: "14px"
  margem: "16px"
  lamina: "22px"
  secao: "26px"
  colunas: "36px"
components:
  lamina:
    backgroundColor: "{colors.violeta-guia}"
    textColor: "{colors.creme}"
    rounded: "{rounded.lamina}"
    padding: "22px 20px 20px"
  button-tocar:
    backgroundColor: "{colors.pessego}"
    textColor: "{colors.violeta-guia}"
    typography: "{typography.label}"
    rounded: "{rounded.pill}"
    padding: "0 24px 0 8px"
    height: "60px"
  button-tocar-hover:
    backgroundColor: "{colors.pessego-claro}"
  troca-opcao:
    backgroundColor: "transparent"
    textColor: "{colors.violeta-guia}"
    typography: "{typography.label}"
    rounded: "{rounded.pill}"
    padding: "0 16px"
    height: "40px"
  troca-opcao-ativa:
    backgroundColor: "{colors.violeta-guia}"
    textColor: "{colors.creme}"
  button-feito:
    backgroundColor: "transparent"
    textColor: "{colors.violeta-guia}"
    typography: "{typography.label}"
    rounded: "{rounded.pill}"
    padding: "0 16px"
    height: "46px"
  button-feito-marcado:
    backgroundColor: "{colors.lavanda-clara}"
    textColor: "{colors.violeta-guia}"
  cal-dia:
    backgroundColor: "transparent"
    textColor: "{colors.tinta}"
    rounded: "{rounded.circulo}"
  cal-dia-futuro:
    textColor: "{colors.futuro}"
  cal-dia-feito:
    backgroundColor: "{colors.violeta-guia}"
    textColor: "{colors.creme}"
---

# Design System: Advento 2026 · página diária

## Overview

**Creative North Star: "A Folha do Guia"**

A página se comporta como uma folha arrancada do Guia de Oração impresso: papel branco, tinta violeta e berinjela, e uma única lâmina violeta onde mora o dia. Tudo o que não é o dia (ações, texto bíblico, calendário, créditos) fica no papel, em tinta, separado por fios finos de lavanda. A densidade é baixa e a hierarquia é curta: nome do dia, leituras, tocar.

O sistema é claro por padrão e casado com o site branco da igreja. A cor forte vive concentrada na lâmina; fora dela o violeta aparece como tinta (títulos, contornos, dias feitos), nunca como fundo de seção. As ilustrações em traço do próprio guia são a única imagem desenhada da página, tingidas de pêssego sobre o violeta.

**Key Characteristics:**
- Uma lâmina violeta por tela, com brilho radial no alto; o resto é papel branco.
- Pêssego e creme existem só sobre o violeta.
- Título do dia em sans apertada com ponto final ("Adonai.").
- Escrituras em serifa de citação, nunca em sans.
- Estrela de quatro pontas como único ornamento e marca do Natal.
- Pílulas e círculos para tudo que se toca; cantos generosos só na lâmina.

## Colors

Uma paleta de papel e tinta com um único campo de cor saturada, o violeta da capa do guia.

### Primary
- **Violeta do Guia** (violeta-guia): fundo da lâmina, contorno da troca Vídeo/Só áudio, preenchimento dos dias feitos, cor do favicon e do `theme-color`. É a cor de identidade.
- **Violeta Luz** (violeta-luz): só no centro do gradiente radial da lâmina, para dar o brilho de página impressa; não aparece como cor chapada.
- **Violeta de Título** (violeta-titulo): tinta violeta no papel para títulos de seção, subtítulos do texto bíblico, números de versículo, links e avisos.
- **Violeta Noite** (violeta-noite): fundo do quadro de vídeo dentro da lâmina enquanto a mídia carrega ou sobra em letterbox.

### Secondary
- **Pêssego do Traço** (pessego): data, leituras, ilustrações em máscara e o botão de tocar, sempre sobre violeta. Também é a cor da seleção de texto e do anel de foco dentro da lâmina.
- **Pêssego Claro** (pessego-claro): só o hover do botão de tocar.
- **Creme de Título** (creme): o título do dia e o texto das opções ativas e dos dias feitos, sobre violeta.

### Neutral
- **Papel** (papel): fundo da página inteira, no iframe e fora dele.
- **Berinjela** (tinta): texto corrido e o corpo das Escrituras.
- **Berinjela Suave** (tinta-suave): metadados, legenda, duração, rodapé e iniciais dos dias da semana.
- **Lavanda** (lavanda): contorno do botão "Marcar como feito" e sublinhado dos links extras.
- **Lavanda Clara** (lavanda-clara): hover das opções e dos dias, fundo do dia marcado como feito.
- **Fio** (fio): os fios horizontais que separam o texto recolhido e o rodapé.
- **Dia Futuro** (futuro): número dos dias que ainda não abriram (5:1 sobre o papel).

### Named Rules
**The Pêssego Só no Violeta Rule.** Pêssego e creme nunca aparecem sobre o papel branco. Se o elemento sai da lâmina, ele vira violeta ou berinjela.

**The Uma Lâmina Rule.** Cada tela tem uma lâmina violeta, a do dia. Calendário, ações e texto ficam no papel.

**The Lavanda Não Fala Sozinha Rule.** Lavanda (1,6:1 sobre o branco) só desenha fios, contornos e hovers. Nenhum estado depende só dela: dia feito é violeta cheio, dia futuro é texto em Dia Futuro.

## Typography

**Display Font:** Plus Jakarta Sans (com system-ui)
**Body Font:** Plus Jakarta Sans, peso 500
**Scripture Font:** Instrument Serif (com Georgia)
**Signature Font:** Libre Caslon Condensed (com Georgia), só na assinatura ADVENTO

**Character:** Uma sans geométrica e calorosa, apertada no título, faz a voz da página; a serifa de citação faz a voz das Escrituras. As três famílias são as do Guia de Oração em PDF.

### Hierarchy
- **Display** (600, clamp(40px, 11vw, 64px); 44–60px a partir de 760px; 38px abaixo de 340px; 0.98; -0.04em): o nome da antífona do dia, em creme sobre a lâmina, sempre com ponto final.
- **Headline** (600, 26px, 1.1, -0.03em): título de seção no papel ("Até o Natal"), em Violeta de Título.
- **Title** (600, 15px, 1.3, -0.01em): referência de cada leitura dentro do texto bíblico.
- **Body** (500, 16px, 1.55): texto corrido; metadados em 13–15px na mesma família.
- **Scripture** (400, 21px; 19px abaixo de 340px; 1.45; máx. 62ch): o texto bíblico integral, com números de versículo em sans 600 10px elevados.
- **Label** (600, 14px, 1): botões, opções e a data na lâmina (esta com 0.02em).
- **Signature** (700, 26px, 0.02em, caixa alta): a palavra ADVENTO no topo, acompanhada de "guia de oração" em Instrument Serif itálico 21px.

### Named Rules
**The Ponto Final Rule.** O título do dia termina em ponto. É frase declarada, não rótulo.

**The Escritura em Serifa Rule.** Todo texto bíblico vai em Instrument Serif; a sans nunca carrega as Escrituras, e a serifa nunca carrega interface.

**The Caslon Só na Assinatura Rule.** Libre Caslon Condensed aparece uma vez, na assinatura ADVENTO, e some quando a página está dentro do site da igreja, que já tem cabeçalho próprio.

## Layout

Coluna única até 759px, com margem lateral de 16px (respeitando a safe area). A partir de 760px o corpo vira duas colunas na proporção 1,3 : 1 com 36px de vão: lâmina e ações à esquerda, calendário à direita. O conteúdo para em 1040px de largura.

A página precisa caber, sem rolagem interna, em dois iframes de altura fixa (cerca de 280×1507 e 980×941). Dentro do iframe o topo some, as margens caem para 4px, o vídeo vertical perde o teto de altura e, com o texto bíblico aberto, o texto rola dentro do espaço que sobra enquanto rodapé (e, no celular, o calendário) saem de cena. Abaixo de 340px a ilustração do canto da lâmina some e os espaçamentos encolhem.

O ritmo vertical é curto: 14px entre lâmina e ações, 12px até o texto recolhido, 26px entre blocos maiores. O calendário é uma grade de 7 colunas com 4px de vão (2px abaixo de 340px), com no máximo 380px de largura, semanas de domingo a sábado e datas reais.

**The Cabe no Iframe Rule.** Toda mudança é testada nos dois tamanhos do iframe; se algo não cabe, sai de cena no modo embutido em vez de criar rolagem.

## Elevation & Depth

O sistema é plano. A profundidade vem do contraste entre o papel e a lâmina, e do gradiente radial dentro dela (Violeta Luz no alto, Violeta do Guia a partir de 62%). A única sombra projetada é a do botão de tocar, que precisa sair da lâmina como o gesto principal da página.

### Shadow Vocabulary
- **Sombra do Play** (`box-shadow: 0 6px 18px rgba(20,16,60,.35)`): só no botão de tocar.
- **Anel de Hoje** (`box-shadow: inset 0 0 0 2px #3F3B8C`): anel interno no dia de hoje; com o dia feito ganha um segundo anel externo pêssego de 3px. É contorno de estado, não elevação.

### Named Rules
**The Plano no Papel Rule.** Nada no papel branco tem sombra. Separação no papel se faz com fios de 1px e espaço.

## Shapes

A lâmina tem cantos generosos (18px; 14px abaixo de 340px) e o quadro de mídia dentro dela, cantos menores (12px). Tudo que se toca é pílula (999px) ou círculo (50%): botão de tocar, troca Vídeo/Só áudio, "Marcar como feito" e os dias do calendário. Contornos têm 1,5px; fios, 1px.

A estrela de quatro pontas (curvas côncavas, em SVG) é a forma-assinatura: favicon, marca do Natal no calendário. As ilustrações do dia vêm do traço do guia e entram como máscara CSS, tingidas de pêssego, em proporção quadrada.

## Components

### Lâmina do dia
Campo violeta com gradiente radial, título em creme, data e leituras em pêssego, ilustração do dia no canto superior direito (56–88px) e o quadro de mídia dentro dela: vertical 9:16 no celular (teto de 68svh ou 640px fora do iframe), 16:9 no computador. Antes do play, uma capa com a ilustração grande e o botão de tocar ocupa o quadro; o vídeo só entra ao tocar.

### Botão de tocar
- **Shape:** pílula (999px), 60px de altura, com um disco violeta de 44px contendo o triângulo pêssego à esquerda.
- **Cor:** fundo pêssego, texto violeta, "Assistir" em 600 17px e a duração em 500 14px a 80% de opacidade.
- **Hover:** fundo Pêssego Claro. **Foco:** anel pêssego de 2px a 3px de distância.

### Troca Vídeo / Só áudio
- **Style:** controle segmentado em pílula, contorno violeta de 1,5px e 3px de respiro interno; opções de 40px de altura.
- **Estado:** a opção ativa é violeta cheio com texto creme; a inativa ganha Lavanda Clara no hover. Uma escolha por vez.

### Marcar como feito
- **Style:** pílula de 46px com contorno lavanda de 1,5px, ícone de círculo e texto violeta; no computador encosta à direita da linha de ações.
- **Hover:** contorno vira violeta. **Marcado:** fundo Lavanda Clara, ícone de check e texto "Dia feito".

### Texto recolhido
Um `details` entre dois fios, com resumo de 52px de altura em Violeta de Título e um sinal de mais que gira 45° ao abrir (0,25s, `cubic-bezier(.16,1,.3,1)`). Dentro, o texto bíblico em Scripture.

### Calendário do Advento
- **Style:** grade de 7 colunas, iniciais D S T Q Q S S em Berinjela Suave, dias como círculos sem fundo.
- **Estados:** hover Lavanda Clara; futuro em Dia Futuro; feito em violeta cheio com número creme; hoje com anel interno violeta; dia aberto com um ponto de 5px na cor do texto; Natal com a estrela de 9px no alto (pêssego quando feito).
- **Movimento:** ao marcar, o dia cresce de 55% a 100% passando por pêssego (0,7s, mesma curva), só sem redução de movimento.

### Links extras
Ícone de traço de 18px e texto em 600 15px, sublinhado lavanda de 1,5px que vira violeta no hover. Alvo de pelo menos 10px de respiro vertical.

## Do's and Don'ts

### Do:
- **Do** manter uma única lâmina violeta (raio 18px) com o gradiente radial de Violeta Luz para Violeta do Guia, e todo o resto sobre papel branco.
- **Do** usar pêssego e creme só sobre violeta; no papel, violeta e berinjela.
- **Do** terminar o título do dia com ponto final, em Plus Jakarta Sans 600 com -0.04em.
- **Do** compor as Escrituras em Instrument Serif 21px, até 62ch, com versículos em sans elevada.
- **Do** desenhar alvos de toque como pílulas ou círculos de pelo menos 40px de altura.
- **Do** usar a estrela de quatro pontas em SVG como único ornamento.
- **Do** testar cada mudança nos iframes de 280×1507 e 980×941, sem rolagem interna.

### Don't:
- **Don't** pôr pêssego ou creme sobre o papel branco.
- **Don't** abrir uma segunda lâmina violeta ou pintar seções inteiras de violeta fora da do dia.
- **Don't** voltar ao pôster preto ou ao quadro de player escuro antes do play; a capa é a ilustração do dia sobre o violeta.
- **Don't** usar Libre Caslon Condensed fora da assinatura ADVENTO.
- **Don't** pôr sombra em elementos do papel; a Sombra do Play é exclusiva do botão de tocar.
- **Don't** indicar estado só com lavanda.
- **Don't** usar rótulos em caixa alta espaçada acima de títulos.
- **Don't** trazer contagem de "dias seguidos" ou outros sinais de sequência para o calendário.

## Imagens e procedência

As ilustrações em `arte/*.png` são traços do Guia de Oração do Advento 2026 em PDF (IPALPHA Educação), usados como máscara CSS e tingidos de pêssego; não são desenhos próprios do projeto e não devem ser redesenhados nem substituídos por ícones. Vídeos, áudios e pôsteres vêm do Cloudflare R2 e são produzidos pela rotina do podcast, fora deste repositório.
