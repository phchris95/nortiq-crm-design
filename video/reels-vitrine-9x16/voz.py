# Monta a voz do Reels "vitrine" (roteiro 2) a partir da gravação do Paulo e grava as legendas com o tempo de cada palavra.
# Uso: python3 video/reels-vitrine-9x16/voz.py <gravação.m4a> [A|B]
#   A = gancho A ("Olha, se você só divulga no status..."), B = gancho B (Reels de teste).
# Saídas: assets/voz.wav (48 kHz, mono) e assets/legendas.js (window.LEGENDAS e window.CENAS).
# Os tempos vêm da transcrição da gravação (vidIQ): cada trecho guarda a última tomada limpa de cada fala.
import json, os, subprocess, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
ORIGEM = sys.argv[1]
GANCHO = (sys.argv[2] if len(sys.argv) > 2 else 'A').upper()

# Palavras da transcrição: "início palavra" ou "início-fim palavra" (a palavra termina onde a próxima começa).
FALAS = {
    'gancho-A': '1.02 Olha, 1.50 se 1.76 você 1.96 só 2.12 divulga 2.50 no 2.64 status 2.96 do 3.14 WhatsApp, 4.06 quem 4.20 vê 4.42 é 4.76 só 4.90 quem 5.04 já 5.18 te 5.26-5.96 conhece.',
    'gancho-B': '7.12 Postou 7.42 promoção 7.88 no 8.02 status 8.42 e 8.66 ninguém 8.84 marcou? 9.40 É 9.82 porque 10.06 só 10.34 quem 10.50 já 10.66 te 10.76 conhece 11.22-11.60 vê.',
    'instagram': '17.98 Aí 18.12 você 18.30 vai 18.44 pro 18.56 Instagram, 19.32 a 19.52 cliente 19.82 chega 20.14 perguntando: 20.86 “quanto 21.18-21.52 é?” 21.74 Você 21.98 demora 22.32 pra 22.46 responder… 22.86 e 23.38 ela 23.50 já 23.64 marcou 23.94 com 24.10-24.42 outra.',
    'site': '25.78 Agora 26.04 olha 26.26 isso 26.48 aqui: 26.90 um 27.24 site 27.52 com 27.78 os 27.96 seus 28.00 trabalhos 28.54 e 28.78 os 28.88 seus 29.00-29.80 serviços. 29.98 Tudo 30.04 num 30.16 só 30.34-30.64 lugar. 30.70 A 31.34 cliente 31.70 já 31.84 chega 32.12 sabendo 32.60 o 32.76 que 32.84-33.06 quer.',
    'botao': '34.20 E 34.42 tem 34.56 o 34.64 botão 34.90 do 35.06 WhatsApp 35.28 em 35.64 todo 35.82-36.10 canto. 36.20 Gostou? 36.88 Clicou, 37.68 e 37.88 já 38.00 está 38.18 falando 38.40 com 38.56-38.84 você.',
    'natal': '40.08 E 40.40 no 40.50 Natal, 40.96 por 41.02 exemplo, 41.60 o 41.78 site 41.98 entra 42.26 no 42.44 clima 42.64-42.92 também.',
    'vitrine': '47.44 É 47.54 tipo 47.78 uma 47.94 vitrine 48.30 que 48.50 trabalha 48.92 até 49.14 de 49.26-49.78 madrugada.',
    'chamada': '52.46 Quer 52.64 uma 52.84-53.10 assim? 53.26 Comenta 53.68 - 53.90 VITRINE 54.18 aqui 54.62 que 54.78 eu 54.86 te 54.98-55.32 mostro.',
}
# Trecho de cada fala na gravação (com folga antes e depois) e a pausa depois dele, no vídeo.
TRECHOS = [
    # o gancho B é 0,46 s mais curto: a pausa depois dele cresce para o resto do vídeo cair nos mesmos tempos
    (f'gancho-{GANCHO}', {'A': (0.92, 6.06), 'B': (7.02, 11.70)}[GANCHO], {'A': 0.30, 'B': 0.76}[GANCHO]),
    ('instagram', (17.90, 24.52), 0.30),
    ('site', (25.70, 33.16), 0.28),
    ('botao', (34.12, 38.94), 0.26),
    ('natal', (40.00, 43.02), 0.30),
    ('vitrine', (47.36, 49.88), 0.22),
    ('chamada', (52.38, 55.42), 0.0),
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
    return [it for it in itens if it[2] != '-']  # "-" marca uma palavra que fica fora da legenda (o "a" antes de VITRINE)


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
    cenas.append({'cena': nome, 'ini': round(agora, 3), 'fim': round(agora + (b - a), 3)})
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
    print(f"  {c['cena']:<10} {c['ini']:7.3f} a {c['fim']:7.3f}")
