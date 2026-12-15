# Monta a voz do Reels "a conta do dono de loja" (roteiro 3) a partir da gravação do Paulo e grava as legendas
# com o tempo de cada palavra.
# Uso: python3 video/reels-conta-9x16/voz.py <gravação.m4a> [A|B]
#   A = gancho A ("Ó, dono de loja..."), B = gancho B ("Cliente comprou uma vez...", Reels de teste).
# Saídas: assets/voz.wav (48 kHz, mono) e assets/legendas.js (window.LEGENDAS e window.CENAS).
# Os tempos vêm da transcrição da gravação (vidIQ): cada trecho guarda a tomada limpa de cada fala.
# A composição monta as cenas a partir de window.CENAS, então os dois ganchos funcionam sem mudar os tempos à mão.
import json, os, subprocess, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
ORIGEM = sys.argv[1]
GANCHO = (sys.argv[2] if len(sys.argv) > 2 else 'A').upper()

# Palavras da transcrição: "início palavra" ou "início-fim palavra" (a palavra termina onde a próxima começa).
FALAS = {
    'gancho-A': '0.84 Ó, 0.98 dono 1.24 de 1.40 loja, 1.96 faz 2.18 essa 2.34 conta 2.60 aqui 2.74-3.28 comigo.',
    'gancho-B': '5.16 Cliente 5.52 comprou 5.84 uma 6.04 vez 6.28 e 6.50 nunca 6.68 mais 6.92-7.40 voltou? 7.50 Faz 7.94 essa 8.16 conta 8.42 aqui 8.58-9.14 comigo.',
    'conta': '11.26 Quantos 11.56 clientes 11.90 compraram 12.44 com 12.58 você 12.84 esse 13.08-13.40 ano? 13.48 Sei 13.68 lá, 14.02 uns 14.04-14.40 cem? 14.46 Quantos 15.06-15.66 voltaram?',
    'problema': '16.68 Pois 16.92 é, 17.26 e 17.48 não 17.60 é 17.68 que 17.76 eles 17.90-18.40 sumiram, 18.48 é 18.72 que 18.84 ninguém 19.06 lembrou 19.40-19.90 deles. 20.02 A 20.24 data 20.42 ficou 20.68 lá 20.84 no 20.94-21.46 caderno, 21.56 perdida 21.96 no 22.12-22.92 WhatsApp.',
    'nortiq': '24.02 Na 24.12 Nortiq, 24.82 cada 25.18 cliente 25.58 tem 25.74 uma 25.90 fichinha 26.32 com 26.52 o 26.62 que 26.70-27.40 comprou. 27.44 Chegou 27.68 a 27.80 época 27.90 da 28.10-28.80 manutenção, 28.86 o 29.10 sistema 29.38 te 29.62-29.94 avisa 29.94 e 30.40 a 30.50 mensagem 30.88 já 31.10 vem 31.20 prontinha 31.72 para 31.90 o 31.94-32.88 WhatsApp.',
    'agenda': '37.64 E 37.78 se 37.82 tem 38.00 um 38.10 serviço 38.42 na 38.56-38.90 rua, 38.98 já 39.18 cai 39.32 na 39.44 agenda 39.62 do 39.80-40.20 técnico 40.24 com 40.44 o 40.52 lembrete 40.86 no 40.98 celular 41.22-41.68 dele.',
    'chamada': '42.82 Quer 42.96 ver 43.12 isso 43.32 funcionando 43.76 na 43.92 sua 44.08-44.44 loja? 44.50 Comenta 45.02 - 45.16 LOJA 45.42 que 45.66 eu 45.74 te 45.84-46.30 mostro.',
}
# Trecho de cada fala na gravação (com folga antes e depois) e a pausa depois dele, no vídeo.
# A agenda usa a segunda tomada (a primeira não tem "com o lembrete").
TRECHOS = [
    (f'gancho-{GANCHO}', {'A': (0.76, 3.36), 'B': (5.08, 9.22)}[GANCHO], 0.40),
    ('conta', (11.18, 15.74), 0.50),
    ('problema', (16.60, 23.00), 0.30),
    ('nortiq', (23.94, 32.96), 0.28),
    ('agenda', (37.56, 41.76), 0.30),
    ('chamada', (42.74, 46.38), 0.0),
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
    return [it for it in itens if it[2] != '-']  # "-" marca uma palavra que fica fora da legenda (o "a" antes de LOJA)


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
