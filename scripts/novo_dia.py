# Acrescenta (ou atualiza) um dia no episodios.json: os links do R2 e o texto bíblico do dia (ARA).
# uso: python3 -I scripts/novo_dia.py <dia 1-27> <AAAA-MM-DD> "<duração>" "<Título>|<livro/cap:ini-fim>" ["<Título>|<ref>" ...]
#   ex.: python3 -I scripts/novo_dia.py 3 2026-12-01 "9 min 40 s" "Salmo 72|sl/72:1-20" "Isaías 11.1-10|is/11:1-10"
# Antes: suba audio.mp3, vertical.mp4 e horizontal.mp4 para s3://advento-2026/<AAAA-MM-DD>/ (ver README).
import json, os, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.dirname(AQUI)
dia, slug, dur, refs = int(sys.argv[1]), sys.argv[2], sys.argv[3], [r.split('|', 1) for r in sys.argv[4:]]
cache = os.path.join(os.path.expanduser('~'), '.cache', 'advento-biblia')
out = subprocess.run([sys.executable, '-I', os.path.join(AQUI, 'biblia.py'), cache] + [k for _, k in refs], capture_output=True, text=True, check=True).stdout
txt = json.loads(out)
textos = []
for titulo, k in refs:
    versos = [[n, ' '.join(t)] for n, t in txt[k] if t]
    falta = [n for n, t in txt[k] if not t]
    if falta: sys.exit(f'{k}: versículos sem texto {falta}; confira a referência')
    textos.append({'titulo': titulo, 'versos': versos})
p = os.path.join(RAIZ, 'episodios.json'); d = json.load(open(p, encoding='utf-8')); R = d['base']
ep = {'dia': dia, 'slug': slug, 'duracao': dur, 'audio': R + slug + '/audio.mp3', 'vertical': R + slug + '/vertical.mp4', 'horizontal': R + slug + '/horizontal.mp4', 'textos': textos}
d['episodios'] = sorted([e for e in d['episodios'] if e['dia'] != dia] + [ep], key=lambda e: e['dia'])
open(p, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1) + '\n')
print(f'dia {dia} ({slug}): ' + ', '.join(f"{t['titulo']} ({len(t['versos'])} vv.)" for t in textos))
