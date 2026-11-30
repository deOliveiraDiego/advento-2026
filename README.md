# Advento 2026 · página diária

Página estática (GitHub Pages) que abre no episódio do dia do Guia de Oração do Advento 2026 da IPALPHA Educação, com o caminho dos 27 dias (29/11 a 25/12). Os vídeos e áudios ficam no Cloudflare R2, no bucket `advento-2026` (URL pública `https://pub-d89ce24c3b7b409aa7af0ed1723f77b4.r2.dev/`). Só quem tem o link acessa: a página fica fora do Google (`noindex`).

## Publicar o dia (2 min)

1. Suba os três arquivos do dia, com as cópias leves de `Brain/Diego/Podcast/.podcast/audios-do-dia/`:
   ```bash
   set -a; . ~/.claude/secrets/deoliveiratech.env; set +a
   export AWS_ACCESS_KEY_ID=$R2_ACCESS_KEY_ID AWS_SECRET_ACCESS_KEY=$R2_SECRET_ACCESS_KEY AWS_DEFAULT_REGION=auto
   D=2026-12-01; A=~/Documentos/projects/Brain/Diego/Podcast/.podcast/audios-do-dia
   aws s3 cp $A/advento-$D.mp3 s3://advento-2026/$D/audio.mp3 --endpoint-url $R2_ENDPOINT --content-type audio/mpeg
   aws s3 cp $A/advento-$D-vertical.mp4 s3://advento-2026/$D/vertical.mp4 --endpoint-url $R2_ENDPOINT --content-type video/mp4
   aws s3 cp $A/advento-$D-video.mp4 s3://advento-2026/$D/horizontal.mp4 --endpoint-url $R2_ENDPOINT --content-type video/mp4
   for f in vertical video; do o=$([ $f = video ] && echo horizontal || echo vertical); ffmpeg -v error -y -ss 4 -i $A/advento-$D-$f.mp4 -frames:v 1 -q:v 5 /tmp/p.jpg; aws s3 cp /tmp/p.jpg s3://advento-2026/$D/poster-$o.jpg --endpoint-url $R2_ENDPOINT --content-type image/jpeg; done
   ```
2. Acrescente o dia: `python3 -I scripts/novo_dia.py 3 2026-12-01 "9 min 40 s" "Salmo 72|sl/72:1-20" "Isaías 11.1-10|is/11:1-10"`. As referências são as mesmas que o episódio lê, com todos os versículos lidos.
3. Faça commit e push. O GitHub Pages atualiza em cerca de 1 min.

## Como a página decide

- **Hoje:** é calculado pela data do aparelho (29/11 = dia 1). Se o episódio de hoje ainda não estiver no `episodios.json`, a página avisa que ele "sai pela manhã".
- **Links:** `#dia-N` abre um dia específico (é o link que o botão do WhatsApp manda) e `#apresentacao` abre o episódio de apresentação.
- **Progresso:** os dias ouvidos ficam no `localStorage` do aparelho, sem login.

O sistema visual está no `DESIGN.md`. Os princípios de UX (revenue-centric-design, Krug, Nielsen) estão no protótipo anotado e no PR #1.

## Mudar o visual sem mexer no ar

A `main` vai direto para o ar (é ela que o site da igreja mostra no iframe). Mudança visual segue este caminho:

1. Branch nova e PR para a `main`.
2. Teste local dentro de um iframe igual ao do Wix: `python3 -m http.server 48731 --bind 127.0.0.1` e abra `http://127.0.0.1:48731/.previa/wix.html`. Lá estão os dois tamanhos que o site usa: 280×1507 no celular e 980×941 no computador. A página precisa caber sem barra de rolagem interna, porque ninguém da equipe consegue mudar essa altura no Wix.
3. Prévia pública em https://deoliveiradiego.github.io/advento-2026-previa/ (repo `advento-2026-previa`, remote `previa`). Ela leva um `.nojekyll` que a `main` não tem, para servir também `/.previa/wix.html`, e não leva as notas de design de `.impeccable/`:
   ```bash
   git switch -c previa-tmp && touch .nojekyll && git rm -rq --cached .impeccable && git add .nojekyll && git commit -m "chore: prévia"
   git push previa previa-tmp:main --force && git switch -f - && git branch -D previa-tmp
   ```
4. Merge do PR só depois do ok do Diego.
