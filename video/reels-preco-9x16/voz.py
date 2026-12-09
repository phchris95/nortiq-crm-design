# Monta a voz do Reels "foi mesmo o preço?" (roteiro 5) a partir da gravação do Paulo e grava as legendas
# com o tempo de cada palavra.
# Uso: python3 video/reels-preco-9x16/voz.py <gravação.m4a> [A|B]
#   A = gancho A ("Perdeu venda esse mês?..."), B = gancho B ("Todo cliente que some achou caro?...", Reels de teste).
# Saídas: assets/voz.wav (48 kHz, mono) e assets/legendas.js (window.LEGENDAS e window.CENAS).
# A composição monta as cenas a partir de window.CENAS, então os dois ganchos funcionam sem mudar os tempos à mão.
import json, os, subprocess, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
ORIGEM = sys.argv[1]
GANCHO = (sys.argv[2] if len(sys.argv) > 2 else 'A').upper()

# Palavras da transcrição da voz já cortada (vidIQ), voltadas para o tempo da gravação:
# "início palavra" ou "início-fim palavra" (a palavra termina onde a próxima começa).
FALAS = {
    'gancho-A': '3.90 Perdeu 4.19 venda 4.41 esse 4.61-4.93 mês? 5.31 Foi 5.45 mesmo 5.65 por 5.85 causa 6.01 do 6.19-6.49 preço?',
    'gancho-B': '9.55 Todo 9.80 cliente 10.24 que 10.34 some 10.60 achou 11.04-11.50 caro? 11.66 Será 11.90-12.42 mesmo?',
    'palpite': '21.73 Todo 21.97 dono 22.29 de 22.45 loja 22.81 acha 23.27 que 23.53 é 23.67 o 23.71 preço, 24.17-24.33 né?',
    'chute': '27.03 Mas 27.21 se 27.33 ninguém 27.57 anota 27.85 o 27.97-28.50 motivo, 28.63 é 28.75-29.30 chute.',
    'motivo': '30.36 Na 30.52-31.10 Nortiq, 31.42 quando 31.58 a 31.68 venda 31.92 não 32.14-32.50 fecha, 32.66 você 32.90 anota 33.24 o 33.50-33.90 porquê. 34.02 Achou 34.30-34.80 caro, 35.02 foi 35.16 pra 35.28 outra 35.48-35.90 loja, 35.96 seja 36.26 lá 36.40 o 36.48 que 36.60-37.08 for.',
    'relatorio': '37.74 Aí 37.94 no 38.04 final 38.28 do 38.50-38.90 mês, 39.02 o 39.14 relatório 39.48 te 39.66 mostra 39.94 o 40.10 que 40.18 vendeu 40.44 e 40.82 o 40.90 que 41.00-41.45 perdeu.',
    'decide': '44.02 E 44.16 você 44.40 decide 44.76 olhando 45.12 o 45.32-45.70 número, 45.76 não 46.02 no 46.20-46.70 achismo.',
    'chamada': '52.31 Quer 52.45 ver 52.61 um 52.73 relatório 53.15 de 53.31-53.85 exemplo? 53.97 Comenta 54.57 RELATÓRIO 55.17 que 55.37 eu 55.45 te 55.59-56.00 mostro.',
}
# Trecho de cada fala na gravação (com folga antes e depois) e a pausa depois dele, no vídeo.
# Ficam as últimas tomadas limpas; as tentativas que pararam no meio saem.
TRECHOS = [
    (f'gancho-{GANCHO}', {'A': (3.83, 6.58), 'B': (9.47, 12.50)}[GANCHO], 0.40),
    ('palpite', (21.72, 24.38), 0.25),
    ('chute', (27.01, 29.36), 0.40),
    ('motivo', (30.30, 37.20), 0.30),
    ('relatorio', (37.68, 41.50), 0.20),
    ('decide', (43.96, 46.76), 0.40),
    ('chamada', (52.22, 56.06), 0.0),
]


def palavras(texto, fim_trecho):
    toks = texto.split(' ')
    itens = []
    for i in range(0, len(toks), 2):
        t, w = toks[i], toks[i + 1]
        if '-' in t:
            a, b = t.split('-')
            itens.append([float(a), float(b) if b else None, w])
        else:
            itens.append([float(t), None, w])
    for i, it in enumerate(itens):
        if it[1] is None:
            it[1] = itens[i + 1][0] if i + 1 < len(itens) else fim_trecho
    return [it for it in itens if it[2] != '-']  # "-" marca uma palavra que fica fora da legenda 


SR = 48000
filtros, rotulos, legendas, cenas = [], [], [], []
agora = 0.0
for k, (nome, (a, b), pausa) in enumerate(TRECHOS):
    filtros.append(f'[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st={b - a - 0.04:.3f}:d=0.04[s{k}]')
    rotulos.append(f'[s{k}]')
    if pausa:
        filtros.append(f'anullsrc=r={SR}:cl=mono,atrim=0:{pausa}[p{k}]')
        rotulos.append(f'[p{k}]')
    desloc = agora - a
    for ini, fim, w in palavras(FALAS[nome], b):
        legendas.append({'t': round(ini + desloc, 3), 'f': round(fim + desloc, 3), 'w': w, 'cena': nome})
    cenas.append({'cena': nome, 'ini': round(agora, 3), 'fim': round(agora + (b - a), 3), 'desloc': round(desloc, 3)})
    agora += (b - a) + pausa

# Voz: só um corte de graves e uma compressão leve (a gravação já é limpa); o volume final vem do finalizar.sh.
filtros.append(''.join(rotulos) + f'concat=n={len(rotulos)}:v=0:a=1,aresample={SR},highpass=f=85,acompressor=threshold=-24dB:ratio=2.5:attack=8:release=120:makeup=3dB,alimiter=limit=0.89[voz]')
saida = os.path.join(AQUI, 'assets', 'voz.wav')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', ORIGEM, '-filter_complex', ';'.join(filtros), '-map', '[voz]', '-ac', '1', '-ar', str(SR), saida], check=True)
with open(os.path.join(AQUI, 'assets', 'legendas.js'), 'w', encoding='utf-8') as f:
    f.write('// Gerado pelo voz.py: cada palavra com o tempo em que é falada no vídeo.\n')
    f.write('window.LEGENDAS = ' + json.dumps(legendas, ensure_ascii=False) + ';\n')
    f.write('window.CENAS = ' + json.dumps(cenas, ensure_ascii=False) + ';\n')
print(f'voz: {agora:.3f} s, gancho {GANCHO}')
for c in cenas:
    print(f"  {c['cena']:<10} {c['ini']:7.3f} a {c['fim']:7.3f}  (gravação + {c['desloc']:.3f})")
