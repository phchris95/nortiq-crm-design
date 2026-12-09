# Ajusta a cópia de um Reels para o gancho B, depois que o voz.py da cópia gerou a voz e as legendas do gancho B.
# Os tempos das animações já saem das legendas; aqui mudam só os valores fixos do index.html: a duração do vídeo,
# da voz e da trilha, e o início de cada efeito sonoro, que anda junto com a voz depois do gancho.
# Uso: python3 video/gancho_b.py <pasta da cópia> <legendas.js da versão A> [efeito=palavra:ajuste ...]
#   efeito=palavra:ajuste  põe o efeito (dentro do gancho) no tempo da palavra do gancho B, mais o ajuste em segundos.
# Imprime "<segundos que o vídeo andou> <nova duração>".
import json, re, sys


def cenas(caminho):
    texto = open(caminho, encoding='utf-8').read()
    return json.loads(re.search(r'window\.CENAS = (.*);', texto).group(1)), json.loads(re.search(r'window\.LEGENDAS = (.*);', texto).group(1))


copia, legendas_a = sys.argv[1], sys.argv[2]
cenas_a, _ = cenas(legendas_a)
cenas_b, palavras_b = cenas(f'{copia}/assets/legendas.js')
anda = round(cenas_b[1]['ini'] - cenas_a[1]['ini'], 3)
limite = cenas_a[0]['fim'] - 0.2  # efeitos a partir do fim do gancho A andam junto com a voz

html = open(f'{copia}/index.html', encoding='utf-8').read()
dur_a = float(re.search(r'const DUR = ([\d.]+);', html).group(1))
dur_b = round(dur_a + anda, 2)
html = html.replace(f'const DUR = {dur_a:g};', f'const DUR = {dur_b:g};')
html = html.replace(f'data-composition-id="main" data-start="0" data-duration="{dur_a:g}"', f'data-composition-id="main" data-start="0" data-duration="{dur_b:g}"')
html = re.sub(r'(<audio id="trilha" [^>]*data-duration=")[\d.]+"', rf'\g<1>{dur_b:g}"', html)
html = re.sub(r'(<audio id="voz" [^>]*data-duration=")[\d.]+"', rf'\g<1>{cenas_b[-1]["fim"]:g}"', html)

fixos = {}
for arg in sys.argv[3:]:
    efeito, resto = arg.split('=')
    palavra, ajuste = resto.split(':')
    t = next(p['t'] for p in palavras_b if p['cena'].startswith('gancho') and re.sub(r'[^\w]', '', p['w'].lower()) == palavra)
    fixos[efeito] = round(t + float(ajuste), 2)


def muda(m):
    efeito, ini = m.group(2), float(m.group(3))
    if efeito in fixos:
        novo = fixos[efeito]
    elif efeito.startswith('sfx') and ini >= limite:
        novo = round(ini + anda, 2)
    else:
        return m.group(0)
    return f'{m.group(1)}data-start="{novo:g}"'


html = re.sub(r'(<audio id="([\w-]+)" [^>]*?)data-start="([\d.]+)"', muda, html)
open(f'{copia}/index.html', 'w', encoding='utf-8').write(html)
print(anda, dur_b)
