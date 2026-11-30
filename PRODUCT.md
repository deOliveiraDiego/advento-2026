# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users
Membros da IPALPHA (Igreja Presbiteriana em Alphaville) que acompanham o Guia de Oração do Advento 2026, de 29/11 a 25/12. Chegam de dois jeitos: pela página do Advento no site da igreja (ipalpha.com.br/advento, Wix, onde a página entra num iframe) ou por link no WhatsApp (#dia-N). Não sabemos se usam mais o celular ou o computador; os dois precisam funcionar. Inclui famílias e pessoas pouco habituadas a tecnologia.

## Product Purpose
Abrir direto na liturgia do dia em vídeo, áudio e texto, mostrar o caminho dos 27 dias e marcar no aparelho, sem login, os dias já feitos. Sucesso: a pessoa abre, toca e ora, sem precisar entender a página.

## Constraints
- Iframe do Wix com altura fixa que ninguém da equipe consegue mudar: cerca de 980×941 px no computador e 280×1507 px no celular. A página precisa caber sem barra de rolagem interna.
- GitHub Pages publica direto da `main` (repo deOliveiraDiego/advento-2026). Mudança visual passa por branch, PR e prévia antes do merge.
- Vídeos e áudios no Cloudflare R2; `episodios.json` alimenta a página.
- Texto bíblico inteiro na tela (ARA). Confissão, antífona, catecismo e bênção literais.
- Página fora do Google (noindex). Uso pessoal/igreja; nada em rede social até os direitos (Projeto Sola/IPB, IPALPHA Educação) estarem resolvidos.

## Brand commitments
- Visual casado com o site da igreja e com o próprio Guia de Oração (decisão do Diego, 30/11/2026): fundo claro, violeta do guia, ilustrações em traço do guia.
- Tipos do guia em PDF: Libre Caslon Condensed (capa), Instrument Serif (citações), Plus Jakarta Sans (texto).

## Voice
Pastoral, simples, sem culpa e sem gamificação (sem "dias seguidos").
