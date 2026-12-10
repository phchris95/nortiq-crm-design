# Reels só com texto e música (sem voz), 1080x1920, 108 BPM, 21,1 s.
# Uso: python3 video/reels-texto-9x16/montar.py [sinais|checklist|link ...]
# Cria video/reels-texto-9x16/<nome>/ com index.html, assets (copiados do instagram-9x16) e a trilha.
# Depois, dentro da pasta: $HF check, $HF snapshot, $HF render -o renders/nortiq-reels-<nome>.mp4 e finalizar.sh.
#
# Estrutura (cortes no tempo da música): gancho no painel azul (1,5 compasso), o miolo em cenas claras
# (6 compassos) e o encerramento no painel azul (2 compassos). A batida entra no fim do gancho.
# Regras do ESTILO.md: só funções que o sistema tem, dados de exemplo (Juliana Prado, Marta Oliveira),
# sem preço dos nossos serviços e sem promessa de resultado.
import os
import shutil
import subprocess
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
VIDEO = os.path.dirname(AQUI)
BASE = os.path.join(VIDEO, "instagram-9x16", "assets")

B = 60 / 108          # um tempo (0,5556 s)
BAR = 4 * B           # um compasso (2,2222 s)
C1 = 1.5 * BAR        # fim do gancho: 3,333 s
CF = 7.5 * BAR        # começo do encerramento: 16,667 s
DUR = 9.5 * BAR       # 21,111 s

ICO = {
    "check": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 9 17l-5-5"/></svg>',
    "zap": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M2.992 16.342a2 2 0 0 1 .094 1.167l-1.065 3.29a1 1 0 0 0 1.236 1.168l3.413-.998a2 2 0 0 1 1.099.092 10 10 0 1 0-4.777-4.719"/></svg>',
    "foto": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect width="18" height="18" x="3" y="3" rx="2"/><circle cx="9" cy="9" r="2"/><path d="m21 15-3.086-3.086a2 2 0 0 0-2.828 0L6 21"/></svg>',
    "pino": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 10c0 4.993-5.539 10.193-7.399 11.799a1 1 0 0 1-1.202 0C9.539 20.193 4 14.993 4 10a8 8 0 0 1 16 0"/><circle cx="12" cy="10" r="3"/></svg>',
    "cel": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect width="14" height="20" x="5" y="2" rx="2"/><path d="M12 18h.01"/></svg>',
    "lista": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M11 6h10"/><path d="M11 12h10"/><path d="M11 18h10"/><path d="m3 6 1 1 2-2"/><path d="m3 12 1 1 2-2"/><path d="m3 18 1 1 2-2"/></svg>',
    "link": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71"/><path d="M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71"/></svg>',
    "lixo": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 6v6l4 2"/><circle cx="12" cy="12" r="10"/></svg>',
    "lido": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M18 6 7 17l-5-5"/><path d="m22 10-7.5 7.5L13 16"/></svg>',
}

CSS = """
@font-face { font-family: "Space Grotesk"; src: url("assets/fonts/space-grotesk-latin-500-normal.woff2") format("woff2"); font-weight: 500; }
@font-face { font-family: "Space Grotesk"; src: url("assets/fonts/space-grotesk-latin-700-normal.woff2") format("woff2"); font-weight: 700; }
@font-face { font-family: "IBM Plex Sans"; src: url("assets/fonts/ibm-plex-sans-latin-400-normal.woff2") format("woff2"); font-weight: 400; }
@font-face { font-family: "IBM Plex Sans"; src: url("assets/fonts/ibm-plex-sans-latin-500-normal.woff2") format("woff2"); font-weight: 500; }
@font-face { font-family: "IBM Plex Sans"; src: url("assets/fonts/ibm-plex-sans-latin-600-normal.woff2") format("woff2"); font-weight: 600; }

/* O essencial fica entre y 250 e y 1600 (em cima e embaixo ficam os botões e a legenda do Instagram). */
* { margin: 0; padding: 0; box-sizing: border-box; }
html, body { overflow: hidden; background: #f7f8fa; }
#root { position: relative; width: 100%; height: 100%; overflow: hidden; font-family: "IBM Plex Sans", sans-serif; color: #0a1826; }
#fundo { position: absolute; inset: 0; background: #f7f8fa; overflow: hidden; }
.mancha { position: absolute; border-radius: 50%; }
#mancha-1 { width: 1000px; height: 1000px; right: -420px; top: -300px; background: radial-gradient(circle, rgba(143,170,200,0.32), rgba(143,170,200,0) 68%); }
#mancha-2 { width: 900px; height: 900px; left: -420px; bottom: -260px; background: radial-gradient(circle, rgba(56,104,155,0.12), rgba(56,104,155,0) 70%); }
.cena { position: absolute; inset: 0; }
.miolo { position: absolute; inset: 0; }
.cartao { background: #ffffff; border-radius: 24px; box-shadow: 0 1px 2px rgba(10,24,38,0.06), 0 0 0 1px #e3e6eb, 0 20px 44px rgba(14,42,71,0.09); }

/* Texto em cima */
.topo { position: absolute; left: 72px; right: 72px; top: 250px; height: 450px; display: flex; flex-direction: column; justify-content: flex-end; gap: 22px; }
.etiqueta { display: flex; align-items: center; gap: 16px; font-weight: 600; font-size: 27px; letter-spacing: 0.14em; text-transform: uppercase; color: #38689b; }
.etiqueta .num { width: 56px; height: 56px; border-radius: 16px; background: #0e2a47; color: #ffffff; font-family: "Space Grotesk", sans-serif; font-size: 32px; letter-spacing: 0; display: flex; align-items: center; justify-content: center; }
.etiqueta .num svg { width: 30px; height: 30px; }
.titulo { font-family: "Space Grotesk", sans-serif; font-weight: 700; font-size: 84px; line-height: 1.03; letter-spacing: -0.03em; color: #0e2a47; text-wrap: balance; }
.titulo .w { display: inline-block; }
.titulo .enfase { color: #38689b; }
.sub { font-size: 36px; line-height: 1.36; color: #4b5563; text-wrap: balance; }

.palco { position: absolute; left: 60px; top: 735px; width: 960px; height: 865px; }
.camera { position: absolute; inset: 0; transform-origin: 50% 40%; }

/* Faixa da solução, embaixo */
.solucao { position: absolute; left: 60px; right: 60px; top: 1350px; height: 230px; padding: 0 40px; border-radius: 30px; background: #0e2a47; box-shadow: 0 26px 50px rgba(14,42,71,0.25); display: flex; align-items: center; gap: 30px; color: #ffffff; font-size: 38px; line-height: 1.3; font-weight: 500; }
.solucao .ok { flex: 0 0 auto; width: 84px; height: 84px; border-radius: 50%; background: #157347; display: flex; align-items: center; justify-content: center; }
.solucao .ok svg { width: 46px; height: 46px; }
.solucao b { color: #8faac8; font-weight: 600; }

/* ---------- Painel azul (gancho e encerramento) ---------- */
.painel { position: absolute; inset: 0; overflow: hidden; }
.azul { position: absolute; inset: 0; background: radial-gradient(1100px 1300px at 75% 15%, #1c4770, #0e2a47 55%, #071b2e); }
.brilho { position: absolute; width: 1500px; height: 1500px; left: -900px; top: -300px; border-radius: 50%; background: radial-gradient(circle, rgba(143,170,200,0.22), rgba(143,170,200,0) 65%); }
.marca { display: flex; align-items: center; gap: 26px; }
.selo { width: 132px; height: 132px; border-radius: 34px; background: #1c4770; box-shadow: 0 0 0 2px rgba(220,228,238,0.25), 0 30px 60px rgba(0,0,0,0.25); display: flex; align-items: center; justify-content: center; }
.selo img { width: 98px; height: 98px; display: block; }
.nome { font-family: "Space Grotesk", sans-serif; font-weight: 700; font-size: 126px; letter-spacing: -0.04em; color: #ffffff; line-height: 1; }
.abre { position: absolute; left: 72px; right: 72px; top: 300px; height: 1250px; display: flex; flex-direction: column; justify-content: center; gap: 70px; }
.gancho { font-family: "Space Grotesk", sans-serif; font-weight: 700; font-size: 108px; line-height: 1.02; letter-spacing: -0.035em; color: #ffffff; text-wrap: balance; }
.gancho .w { display: inline-block; }
.gancho .enfase { color: #8faac8; }
.gancho-sub { font-size: 42px; line-height: 1.3; color: #dce4ee; display: flex; align-items: center; gap: 18px; }
.gancho-sub i { width: 18px; height: 18px; border-radius: 50%; background: #8faac8; display: block; }

.fim { position: absolute; left: 60px; right: 60px; top: 250px; height: 1350px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 46px; }
.fim-frase { font-size: 66px; line-height: 1.16; color: #ffffff; font-weight: 500; text-align: center; letter-spacing: -0.01em; text-wrap: balance; max-width: 900px; }
.fim-frase .w { display: inline-block; }
.fim-frase .enfase { color: #8faac8; }
.chamada { display: flex; flex-direction: column; align-items: center; gap: 22px; margin-top: 10px; }
.conheca { font-size: 30px; font-weight: 600; letter-spacing: 0.16em; text-transform: uppercase; color: #8faac8; }
.pilula { display: flex; align-items: center; gap: 20px; padding: 24px 52px; border-radius: 999px; background: #ffffff; color: #0e2a47; font-family: "Space Grotesk", sans-serif; font-weight: 700; font-size: 60px; letter-spacing: -0.01em; }
.pilula .zap { width: 64px; height: 64px; border-radius: 50%; background: #157347; color: #ffffff; display: flex; align-items: center; justify-content: center; }
.pilula .zap svg { width: 36px; height: 36px; }
.site { font-family: "Space Grotesk", sans-serif; font-weight: 500; font-size: 40px; color: #dce4ee; }
"""

JS_BASE = """
function quebrar(el) {
  const partes = [];
  for (const n of Array.from(el.childNodes)) {
    const destaque = n.nodeType === 1;
    for (const p of n.textContent.split(/\\s+/).filter(Boolean)) partes.push(`<span class="w ${destaque ? "enfase" : ""}">${p}</span>`);
  }
  el.innerHTML = partes.join(" ");
}
document.querySelectorAll(".titulo, .gancho, .fim-frase").forEach(quebrar);

const tl = gsap.timeline({ paused: true });
const O = "power3.out", IO = "power2.inOut";
function entra(cena, t) {
  tl.fromTo(`${cena} .etiqueta`, { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.4, ease: O }, t);
  tl.fromTo(`${cena} .titulo .w`, { opacity: 0, y: 42 }, { opacity: 1, y: 0, duration: 0.5, ease: O, stagger: 0.045 }, t + 0.06);
  tl.fromTo(`${cena} .palco`, { opacity: 0, y: 80 }, { opacity: 1, y: 0, duration: 0.6, ease: O }, t + 0.1);
}
function sai(miolo, t) { tl.to(miolo, { opacity: 0, x: -80, duration: 0.32, ease: "power2.in" }, t); }
function camera(id, t0, t1) { tl.fromTo(id, { scale: 1 }, { scale: 1.035, duration: t1 - t0, ease: "none" }, t0); }
function solucao(id, t) { tl.fromTo(id, { opacity: 0, y: 60 }, { opacity: 1, y: 0, duration: 0.5, ease: O }, t); tl.fromTo(`${id} .ok`, { scale: 0 }, { scale: 1, duration: 0.45, ease: "back.out(2.2)" }, t + 0.2); }

tl.fromTo("#mancha-1", { x: 0, y: 0 }, { x: -140, y: 160, duration: %(DUR)s, ease: "sine.inOut" }, 0);
tl.fromTo("#mancha-2", { x: 0, y: 0 }, { x: 160, y: -120, duration: %(DUR)s, ease: "sine.inOut" }, 0);

// Gancho: no quadro 0 a marca já aparece; a frase está inteira antes de 1 s
tl.fromTo("#brilho-abre", { x: 0, y: 0 }, { x: 700, y: 500, duration: %(C1)s, ease: "sine.inOut" }, 0);
tl.fromTo("#selo-abre", { opacity: 0.35, scale: 0.72, rotation: -10 }, { opacity: 1, scale: 1, rotation: 0, duration: 0.5, ease: "back.out(1.7)" }, 0);
tl.fromTo("#nome-abre", { opacity: 0, x: -50 }, { opacity: 1, x: 0, duration: 0.45, ease: O }, 0.06);
tl.fromTo("#gancho .w", { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: 0.4, ease: O, stagger: 0.05 }, 0.12);
tl.fromTo("#gancho-sub", { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.4, ease: O }, 1.1);
tl.to("#m-abre", { opacity: 0, y: -70, duration: 0.3, ease: "power2.in" }, %(C1)s - 0.3);
tl.fromTo("#painel-abre", { yPercent: 0 }, { yPercent: -100, duration: 0.48, ease: "power3.inOut" }, %(C1)s - 0.24);

// Encerramento
tl.fromTo("#painel-fim", { yPercent: 100 }, { yPercent: 0, duration: 0.48, ease: "power3.inOut" }, %(CF)s - 0.23);
tl.fromTo("#brilho-fim", { x: 700, y: 900 }, { x: 300, y: 300, duration: %(FIMDUR)s, ease: "sine.inOut" }, %(CF)s - 0.23);
tl.fromTo("#selo-fim", { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.5, ease: "back.out(1.6)" }, %(CF)s + 0.1);
tl.fromTo("#nome-fim", { opacity: 0, x: -40 }, { opacity: 1, x: 0, duration: 0.45, ease: O }, %(CF)s + 0.2);
tl.fromTo("#frase-fim .w", { opacity: 0, y: 26 }, { opacity: 1, y: 0, duration: 0.4, ease: O, stagger: 0.04 }, %(CF)s + 0.45);
tl.fromTo("#chamada", { opacity: 0, y: 20, scale: 0.95 }, { opacity: 1, y: 0, scale: 1, duration: 0.5, ease: "back.out(1.6)" }, %(CHAMADA)s);
tl.fromTo("#m-fim", { scale: 1 }, { scale: 1.025, duration: %(FIMDUR)s, ease: "none" }, %(CF)s);
"""


def r3(x):
    return f"{x:.3f}".rstrip("0").rstrip(".")


def pagina(nome, titulo_doc, gancho, gancho_sub, cenas_html, cenas_js, fim_frase, chamada_html, sfx, extra_css=""):
    """cenas_html: lista de (id, ini, fim, html). sfx: lista de (arquivo, t_do_pico, volume)."""
    secoes = []
    for i, (cid, ini, fim, html) in enumerate(cenas_html):
        s0 = ini - 0.3
        secoes.append(f'      <section id="{cid}" class="cena clip" data-start="{r3(s0)}" data-duration="{r3(fim + 0.12 - s0)}" data-track-index="{i + 1}">\n{html}\n      </section>')
    n = len(cenas_html)
    abre = f"""      <section id="c-abre" class="cena clip" data-start="0" data-duration="{r3(C1 + 0.3)}" data-track-index="{n + 1}" style="z-index:5">
        <div class="painel" id="painel-abre" data-layout-allow-overflow>
          <div class="azul"></div>
          <div class="brilho" id="brilho-abre"></div>
          <div class="abre" id="m-abre">
            <div class="marca"><div class="selo" id="selo-abre"><img src="assets/logo.png" alt="" /></div><div class="nome" id="nome-abre">Nortiq</div></div>
            <div class="gancho" id="gancho">{gancho}</div>
            <div class="gancho-sub" id="gancho-sub"><i></i>{gancho_sub}</div>
          </div>
        </div>
      </section>"""
    fim = f"""      <section id="c-fim" class="cena clip" data-start="{r3(CF - 0.25)}" data-duration="{r3(DUR - CF + 0.25)}" data-track-index="{n + 2}" style="z-index:5">
        <div class="painel" id="painel-fim" data-layout-allow-overflow>
          <div class="azul"></div>
          <div class="brilho" id="brilho-fim"></div>
          <div class="fim" id="m-fim">
            <div class="marca"><div class="selo" id="selo-fim"><img src="assets/logo.png" alt="" /></div><div class="nome" id="nome-fim">Nortiq</div></div>
            <div class="fim-frase" id="frase-fim">{fim_frase}</div>
            <div class="chamada" id="chamada">{chamada_html}</div>
          </div>
        </div>
      </section>"""
    # Efeitos: cada um começa um pouco antes do momento, para o pico cair na ação (ESTILO.md)
    antes = {"whoosh": 0.165, "click": 0.053, "pop": 0.122, "notification": 0.232, "chime": 0.421, "sparkle": 0.1, "impact-bass-1": 0.0}
    durs = {"whoosh": 0.57, "click": 0.36, "pop": 0.72, "notification": 1.3, "chime": 1.9, "sparkle": 1.0, "impact-bass-1": 2.1}
    audios = [f'      <audio id="trilha" src="assets/trilha.wav" data-start="0" data-duration="{r3(DUR)}" data-track-index="20" data-volume="0.22"></audio>']
    for k, (arq, t, vol) in enumerate(sfx):
        t0 = max(0.0, t - antes[arq])
        audios.append(f'      <audio id="sfx-{k + 1}" src="assets/sfx/{arq}.mp3" data-start="{r3(t0)}" data-duration="{durs[arq]}" data-track-index="{21 + k}" data-volume="{vol}"></audio>')
    chamada_t = CF + 1.0
    js = JS_BASE % {"DUR": r3(DUR), "C1": r3(C1), "CF": r3(CF), "FIMDUR": r3(DUR - CF + 0.23), "CHAMADA": r3(chamada_t)}
    return f"""<!doctype html>
<html lang="pt-BR">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>{titulo_doc}</title>
    <script src="assets/gsap.min.js"></script>
    <style>{CSS}{extra_css}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{r3(DUR)}" data-width="1080" data-height="1920">
      <div id="fundo"><div id="mancha-1" class="mancha"></div><div id="mancha-2" class="mancha"></div></div>
{chr(10).join(secoes)}
{abre}
{fim}
      <!-- Trilha instrumental original (108 BPM, a batida entra no fim do gancho) e efeitos da biblioteca do HyperFrames -->
{chr(10).join(audios)}
    </div>
    <script>
{js}
{cenas_js}
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""


ZAP_FIM = f'<div class="conheca">Chame no WhatsApp</div><div class="pilula"><span class="zap">{ICO["zap"]}</span>(11) 93472-7720</div>'


# ---------------------------------------------------------------- 1. Três sinais (Nortiq CRM)
def sinais():
    t1, t2, t3 = C1, C1 + 2 * BAR, C1 + 4 * BAR
    css = """
.orc { position: absolute; left: 0; top: 0; width: 960px; padding: 32px 36px; display: flex; flex-direction: column; gap: 10px; }
.orc .cod { display: flex; justify-content: space-between; font-size: 22px; color: #6b7280; font-weight: 500; letter-spacing: 0.02em; }
.orc .cli { font-size: 40px; font-weight: 600; color: #0a1826; }
.orc .prod { font-size: 28px; color: #6b7280; }
.orc .valor { font-family: "Space Grotesk", sans-serif; font-weight: 700; font-size: 46px; color: #0a1826; margin-top: 6px; }
.etapas { position: absolute; left: 0; top: 330px; width: 960px; height: 130px; display: flex; gap: 24px; }
.etapa { position: relative; flex: 1; border-radius: 22px; background: #ffffff; box-shadow: 0 0 0 2px #e3e6eb; display: flex; align-items: center; justify-content: center; font-size: 30px; font-weight: 600; color: #6b7280; }
.etapa.v { color: #157347; }
.marcador { position: absolute; left: 0; top: 330px; width: 304px; height: 130px; border-radius: 22px; box-shadow: 0 0 0 5px #1c4770, 0 16px 30px rgba(14,42,71,0.18); }
.fechou { position: absolute; right: -18px; top: -18px; width: 62px; height: 62px; border-radius: 50%; background: #157347; color: #ffffff; display: flex; align-items: center; justify-content: center; box-shadow: 0 8px 18px rgba(21,115,71,0.35); }
.fechou svg { width: 34px; height: 34px; }

.ficha { position: absolute; left: 0; top: 0; width: 960px; padding: 32px 36px; display: flex; flex-direction: column; gap: 24px; }
.ficha-topo { display: flex; align-items: center; gap: 22px; }
.av { width: 84px; height: 84px; border-radius: 50%; background: #dce4ee; color: #0e2a47; font-weight: 600; font-size: 31px; display: flex; align-items: center; justify-content: center; }
.nm { font-size: 38px; font-weight: 600; color: #0a1826; }
.ds { font-size: 24px; color: #6b7280; margin-top: 2px; }
.revisao { display: flex; align-items: center; gap: 18px; padding: 18px 20px; border-radius: 18px; background: #fff8eb; box-shadow: inset 0 0 0 1px #f2dcae; }
.revisao i { width: 16px; height: 16px; border-radius: 50%; background: #c98a1a; display: block; }
.revisao .a { font-size: 29px; font-weight: 600; color: #0a1826; }
.revisao .b { font-size: 23px; color: #6b7280; }
.revisao .dias { margin-left: auto; font-size: 23px; font-weight: 600; color: #845200; background: #fbf0dc; padding: 8px 16px; border-radius: 999px; }
.botao-zap { align-self: flex-start; display: flex; align-items: center; gap: 14px; padding: 18px 30px; border-radius: 16px; background: #157347; color: #ffffff; font-size: 29px; font-weight: 600; }
.botao-zap svg { width: 32px; height: 32px; }
.balao { position: absolute; right: 0; top: 400px; width: 700px; padding: 22px 26px 14px; border-radius: 26px 8px 26px 26px; background: #d9fdd3; box-shadow: 0 1px 1px rgba(0,0,0,0.08), 0 20px 40px rgba(14,42,71,0.14); }
.balao .msg { font-size: 30px; line-height: 1.4; color: #0a1826; }
.balao .hora { margin-top: 6px; display: flex; justify-content: flex-end; align-items: center; gap: 6px; font-size: 21px; color: #586070; }
.balao .hora svg { width: 26px; height: 26px; color: #3a8fd6; }

.kpi { position: absolute; left: 0; top: 0; width: 960px; height: 210px; padding: 30px 36px; border-radius: 24px; background: #0e2a47; box-shadow: 0 24px 50px rgba(14,42,71,0.28); display: flex; flex-direction: column; gap: 6px; }
.kpi .rot { font-size: 27px; font-weight: 600; color: #dce4ee; }
.kpi .num { font-family: "Space Grotesk", sans-serif; font-weight: 700; font-size: 84px; letter-spacing: -0.02em; color: #ffffff; line-height: 1.05; }
.meta { position: absolute; left: 0; top: 240px; width: 960px; padding: 32px 36px; display: flex; flex-direction: column; gap: 18px; }
.meta .rot { font-size: 22px; font-weight: 600; letter-spacing: 0.14em; color: #6b7280; }
.meta .linha { display: flex; align-items: baseline; gap: 18px; }
.meta .grande { font-family: "Space Grotesk", sans-serif; font-weight: 700; font-size: 72px; letter-spacing: -0.03em; color: #0e2a47; line-height: 1; }
.meta .de { font-size: 30px; color: #6b7280; }
.barra { width: 100%; height: 24px; border-radius: 999px; background: #e3e6eb; overflow: hidden; }
.barra i { display: block; width: 100%; height: 100%; border-radius: 999px; background: linear-gradient(90deg, #1c4770, #0e2a47); transform-origin: 0 50%; }
.meta .falta { font-size: 27px; color: #4b5563; }
"""
    c1 = f"""        <div class="miolo" id="m-s1">
          <div class="topo"><div class="etiqueta"><span class="num">1</span>Sinal 1 de 3</div><div class="titulo">O orçamento <em>se perdeu</em> na conversa do WhatsApp.</div></div>
          <div class="palco"><div class="camera" id="cam-s1">
            <div class="orc cartao" id="orc"><div class="cod"><span>ORC-0412</span><span>Aquecedor a gás</span></div><div class="cli">Juliana Prado</div><div class="prod">Aquecedor a gás Rinnai, com instalação</div><div class="valor">R$ 4.740</div></div>
            <div class="etapas"><div class="etapa">Enviado</div><div class="etapa">Negociando</div><div class="etapa v" id="etapa-v">Venda fechada<div class="fechou" id="fechou">{ICO["check"]}</div></div></div>
            <div class="marcador" id="marcador" data-layout-allow-overlap></div>
          </div></div>
          <div class="solucao" id="sol-1"><span class="ok">{ICO["check"]}</span><div><b>No Nortiq,</b> cada orçamento fica na sua etapa, do envio à venda fechada.</div></div>
        </div>"""
    c2 = f"""        <div class="miolo" id="m-s2">
          <div class="topo"><div class="etiqueta"><span class="num">2</span>Sinal 2 de 3</div><div class="titulo">Ninguém lembra <em>da revisão do cliente.</em></div></div>
          <div class="palco"><div class="camera" id="cam-s2">
            <div class="ficha cartao" id="ficha">
              <div class="ficha-topo"><span class="av">MO</span><div><div class="nm">Marta Oliveira</div><div class="ds">Cliente desde outubro de 2025 · Taubaté</div></div></div>
              <div class="revisao" id="revisao"><i></i><div><div class="a">Revisão anual</div><div class="b">Manutenção do aquecedor</div></div><span class="dias">em 5 dias</span></div>
              <div class="botao-zap" id="botao-zap">{ICO["zap"]}Avisar no WhatsApp</div>
            </div>
            <div class="balao" id="balao" data-layout-allow-overlap><div class="msg">Olá, Marta! Aqui é da Casa do Aquecedor. Já faz 1 ano da instalação. Vamos marcar a revisão?</div><div class="hora">09:12 {ICO["lido"]}</div></div>
          </div></div>
          <div class="solucao" id="sol-2"><span class="ok">{ICO["check"]}</span><div><b>No Nortiq,</b> o sistema avisa e a mensagem já vem pronta para o WhatsApp.</div></div>
        </div>"""
    c3 = f"""        <div class="miolo" id="m-s3">
          <div class="topo"><div class="etiqueta"><span class="num">3</span>Sinal 3 de 3</div><div class="titulo">No fim do mês, <em>não sabe quanto entrou.</em></div></div>
          <div class="palco"><div class="camera" id="cam-s3">
            <div class="kpi" id="kpi"><div class="rot">Receita do mês</div><div class="num" id="n-receita">R$ 0</div></div>
            <div class="meta cartao" id="meta">
              <div class="rot">META DE VENDAS · OUTUBRO</div>
              <div class="linha"><span class="grande" id="n-meta">R$ 0</span><span class="de">de R$ 24.000</span></div>
              <div class="barra"><i id="barra"></i></div>
              <div class="falta" id="n-falta">Faltam R$ 5.580 para bater a meta</div>
            </div>
          </div></div>
          <div class="solucao" id="sol-3"><span class="ok">{ICO["check"]}</span><div><b>No Nortiq,</b> o painel mostra as vendas, a conversão e a meta do mês.</div></div>
        </div>"""
    cenas = [("c-s1", t1, t2, c1), ("c-s2", t2, t3, c2), ("c-s3", t3, CF, c3)]
    js = f"""
// Sinal 1: o orçamento anda pelas etapas
entra("#c-s1", {r3(t1 - 0.1)}); camera("#cam-s1", {r3(t1)}, {r3(t2)});
tl.fromTo("#orc", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.45, ease: O }}, {r3(t1 + 0.15)});
tl.fromTo("#c-s1 .etapa", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: O, stagger: 0.07 }}, {r3(t1 + 0.3)});
tl.fromTo("#marcador", {{ opacity: 0, x: 0 }}, {{ opacity: 1, duration: 0.3 }}, {r3(t1 + 0.6)});
tl.to("#marcador", {{ x: 328, duration: 0.4, ease: IO }}, {r3(t1 + 3 * B - 0.2)});
tl.to("#marcador", {{ x: 656, duration: 0.4, ease: IO }}, {r3(t1 + 5 * B - 0.2)});
tl.to("#marcador", {{ boxShadow: "0 0 0 5px #157347, 0 16px 30px rgba(21,115,71,0.25)", duration: 0.2 }}, {r3(t1 + 5 * B)});
tl.fromTo("#fechou", {{ opacity: 0, scale: 0 }}, {{ opacity: 1, scale: 1, duration: 0.45, ease: "back.out(2.2)" }}, {r3(t1 + 5 * B)});
solucao("#sol-1", {r3(t1 + 2 * B)});
sai("#m-s1", {r3(t2 - 0.23)});

// Sinal 2: a revisão chega e a mensagem vem pronta
entra("#c-s2", {r3(t2 - 0.1)}); camera("#cam-s2", {r3(t2)}, {r3(t3)});
tl.fromTo("#ficha", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.45, ease: O }}, {r3(t2 + 0.1)});
tl.fromTo("#revisao", {{ opacity: 0, x: -20 }}, {{ opacity: 1, x: 0, duration: 0.35, ease: O }}, {r3(t2 + 0.35)});
tl.fromTo("#revisao", {{ scale: 1 }}, {{ scale: 1.03, duration: 0.2, ease: O, yoyo: true, repeat: 1 }}, {r3(t2 + 2 * B)});
tl.fromTo("#botao-zap", {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: O }}, {r3(t2 + 0.5)});
tl.to("#botao-zap", {{ scale: 0.93, duration: 0.1, ease: "power2.in" }}, {r3(t2 + 4 * B - 0.1)});
tl.to("#botao-zap", {{ scale: 1, duration: 0.25, ease: "back.out(2)" }}, {r3(t2 + 4 * B)});
tl.fromTo("#balao", {{ opacity: 0, y: 40, scale: 0.95 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.4, ease: O }}, {r3(t2 + 4.5 * B)});
solucao("#sol-2", {r3(t2 + 2 * B)});
sai("#m-s2", {r3(t3 - 0.23)});

// Sinal 3: a receita e a meta do mês
entra("#c-s3", {r3(t3 - 0.1)}); camera("#cam-s3", {r3(t3)}, {r3(CF)});
tl.fromTo("#kpi", {{ opacity: 0, y: 28 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: O }}, {r3(t3 + 0.1)});
tl.fromTo("#meta", {{ opacity: 0, y: 28 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: O }}, {r3(t3 + 0.3)});
tl.fromTo("#barra", {{ scaleX: 0 }}, {{ scaleX: 0.7675, duration: 0.9, ease: "power2.out" }}, {r3(t3 + 0.55)});
tl.fromTo("#n-falta", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, {r3(t3 + 1.4)});
solucao("#sol-3", {r3(t3 + 2 * B)});

const reais = (v) => "R$ " + String(Math.round(v)).replace(/\\B(?=(\\d{{3}})+(?!\\d))/g, ".");
const suave = (x) => 1 - Math.pow(1 - x, 3);
const em = (t, t0, dur, a, b) => (t <= t0 ? a : t >= t0 + dur ? b : a + (b - a) * suave((t - t0) / dur));
const nRec = document.querySelector("#n-receita"), nMeta = document.querySelector("#n-meta");
tl.to({{ tique: 0 }}, {{ tique: 1, duration: {r3(DUR)}, ease: "none", onUpdate: function () {{
  const t = tl.time();
  nRec.textContent = reais(em(t, {r3(t3 + 0.2)}, 0.9, 0, 18420));
  nMeta.textContent = reais(em(t, {r3(t3 + 0.55)}, 0.9, 0, 18420));
}} }}, 0);
"""
    sfx = [("impact-bass-1", 0.05, 0.16), ("whoosh", C1 - 0.1, 0.16),
           ("click", t1 + 3 * B, 0.22), ("click", t1 + 5 * B - 0.1, 0.22), ("pop", t1 + 5 * B + 0.05, 0.13),
           ("whoosh", t2, 0.12), ("click", t2 + 4 * B - 0.05, 0.3), ("pop", t2 + 4.5 * B + 0.1, 0.1),
           ("whoosh", t3, 0.12), ("sparkle", t3 + 1.3, 0.07),
           ("whoosh", CF, 0.16), ("chime", CF + 1.1, 0.3)]
    fim_html = '<div class="conheca">Comente a palavra</div><div class="pilula">LOJA</div><div class="site">e eu te mostro o sistema funcionando</div>'
    return pagina("sinais", "Nortiq: 3 sinais de que sua loja precisa de um sistema (Reels, 9:16)",
                  "3 sinais de que a sua loja <em>precisa de um sistema</em>", "Quantos você marca?",
                  cenas, js, "Marcou algum? <em>Dá para organizar.</em>", fim_html, sfx, css)


# ---------------------------------------------------------------- 2. Checklist do site
def checklist():
    t1 = C1
    css = """
.lista { position: absolute; left: 0; top: 0; width: 960px; padding: 18px 0; display: flex; flex-direction: column; }
.item { position: relative; height: 196px; display: flex; align-items: center; gap: 30px; padding: 0 34px; border-radius: 22px; }
.item + .item { margin-top: 6px; }
.item .caixa { flex: 0 0 auto; width: 76px; height: 76px; border-radius: 20px; box-shadow: inset 0 0 0 3px #8faac8; display: flex; align-items: center; justify-content: center; position: relative; }
.item .caixa .v { position: absolute; inset: 0; border-radius: 20px; background: #157347; color: #ffffff; display: flex; align-items: center; justify-content: center; }
.item .caixa svg { width: 44px; height: 44px; }
.item .ic { color: #38689b; width: 34px; height: 34px; }
.item .tx .a { font-family: "Space Grotesk", sans-serif; font-weight: 700; font-size: 44px; line-height: 1.1; letter-spacing: -0.02em; color: #0e2a47; display: flex; align-items: center; gap: 14px; }
.item .tx .a svg { width: 38px; height: 38px; color: #38689b; flex: 0 0 auto; }
.item .tx .b { margin-top: 8px; font-size: 29px; line-height: 1.35; color: #4b5563; }
.foco { position: absolute; left: 0; top: 18px; height: 196px; width: 960px; border-radius: 22px; background: #ffffff; box-shadow: 0 0 0 2px #dce4ee, 0 20px 44px rgba(14,42,71,0.12); }
"""
    itens = [
        ("zap", "Botão do WhatsApp à vista", "O cliente chama você em um toque, sem copiar número."),
        ("foto", "Fotos do seu trabalho", "Um portfólio organizado, e não fotos soltas na conversa."),
        ("pino", "Endereço e horário", "Fáceis de achar: ninguém precisa perguntar duas vezes."),
        ("cel", "Feito para o celular", "É no celular que o seu cliente vai abrir o site."),
    ]
    linhas = "\n".join(
        f'              <div class="item" id="item-{i + 1}"><span class="caixa"><span class="v" id="v-{i + 1}">{ICO["check"]}</span></span><div class="tx"><div class="a">{ICO[ic]}{a}</div><div class="b">{b}</div></div></div>'
        for i, (ic, a, b) in enumerate(itens))
    c1 = f"""        <div class="miolo" id="m-l">
          <div class="topo" style="height:440px"><div class="etiqueta"><span class="num">{ICO["lista"]}</span>Checklist · salve este post</div><div class="titulo">O que um bom site <em>precisa ter</em></div></div>
          <div class="palco"><div class="camera" id="cam-l">
            <div class="foco" id="foco" data-layout-allow-overlap></div>
            <div class="lista" id="lista">
{linhas}
            </div>
          </div></div>
        </div>"""
    cenas = [("c-l", t1, CF, c1)]
    passo = 1.5 * BAR
    js = [f'entra("#c-l", {r3(t1 - 0.1)}); camera("#cam-l", {r3(t1)}, {r3(CF)});']
    sfx = [("impact-bass-1", 0.05, 0.16), ("whoosh", C1 - 0.1, 0.16)]
    for i in range(4):
        ti = t1 + 0.25 + i * passo
        tv = ti + 2 * B
        js.append(f'tl.fromTo("#item-{i + 1}", {{ opacity: 0, x: 40 }}, {{ opacity: 1, x: 0, duration: 0.45, ease: O }}, {r3(ti)});')
        if i == 0:
            js.append(f'tl.fromTo("#foco", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, {r3(ti)});')
        else:
            js.append(f'tl.to("#foco", {{ y: {i * 202}, duration: 0.4, ease: IO }}, {r3(ti - 0.1)});')
        js.append(f'tl.fromTo("#v-{i + 1}", {{ opacity: 0, scale: 0.3 }}, {{ opacity: 1, scale: 1, duration: 0.4, ease: "back.out(2.2)" }}, {r3(tv)});')
        sfx.append(("pop", tv + 0.05, 0.12))
    js.append(f'tl.to("#foco", {{ opacity: 0, duration: 0.4 }}, {r3(t1 + 0.25 + 4 * passo - 0.9)});')
    sfx += [("whoosh", CF, 0.16), ("chime", CF + 1.1, 0.3)]
    return pagina("checklist", "Nortiq: o que um bom site precisa ter (Reels, 9:16)",
                  "Vai fazer um site? <em>Confira estas 4 coisas.</em>", "Salve para não esquecer.",
                  cenas, "\n".join(js), "Quer um site <em>com tudo isso?</em>", ZAP_FIM, sfx, css)


# ---------------------------------------------------------------- 3. Um link só (site)
def link():
    t1, t2 = C1, C1 + 3 * BAR
    cores = ["#e7d5cf", "#d3dde8", "#ecdcc8", "#d9d2e6", "#cfe0d8", "#ead0d6", "#dfe4ec", "#e9e0cf", "#d6dbe4"]
    fotos = "".join(f'<span class="foto" style="background:{c}">{ICO["foto"]}</span>' for c in cores)
    css = """
.chat { position: absolute; left: 0; top: 0; width: 960px; height: 865px; overflow: hidden; display: flex; flex-direction: column; }
.chat-topo { display: flex; align-items: center; gap: 18px; padding: 20px 28px; background: #0f5a37; color: #ffffff; }
.avatar { width: 60px; height: 60px; border-radius: 50%; background: #e4f0ea; color: #0f5a37; font-weight: 600; font-size: 24px; display: flex; align-items: center; justify-content: center; }
.chat-topo .quem { font-size: 28px; font-weight: 600; }
.chat-topo .onde { font-size: 20px; opacity: 0.8; }
.chat-corpo { position: relative; flex: 1; background: #efeae2; padding: 28px; display: flex; flex-direction: column; gap: 18px; }
.recebe { align-self: flex-start; max-width: 720px; padding: 18px 24px; border-radius: 8px 26px 26px 26px; background: #ffffff; font-size: 31px; line-height: 1.38; color: #0a1826; box-shadow: 0 1px 1px rgba(0,0,0,0.08); }
.manda { position: relative; align-self: flex-end; padding: 10px; border-radius: 26px 8px 26px 26px; background: #d9fdd3; box-shadow: 0 1px 1px rgba(0,0,0,0.08); }
.grade-fotos { display: grid; grid-template-columns: repeat(3, 150px); gap: 8px; }
.foto { position: relative; width: 150px; height: 150px; border-radius: 16px; display: flex; align-items: center; justify-content: center; color: rgba(10,24,38,0.28); }
.foto svg { width: 46px; height: 46px; }
.mais { position: absolute; right: 10px; bottom: 10px; width: 150px; height: 150px; border-radius: 16px; background: rgba(10,24,38,0.55); color: #ffffff; font-family: "Space Grotesk", sans-serif; font-weight: 700; font-size: 52px; display: flex; align-items: center; justify-content: center; }
.previa { width: 600px; border-radius: 18px; overflow: hidden; background: #ffffff; }
.previa .img { height: 260px; background: radial-gradient(500px 300px at 80% 0%, #38689b, #0e2a47 70%); padding: 26px 30px; display: flex; flex-direction: column; justify-content: space-between; }
.previa .barra-site { display: flex; gap: 8px; }
.previa .barra-site i { width: 12px; height: 12px; border-radius: 50%; background: rgba(220,228,238,0.5); display: block; }
.previa .h { font-family: "Space Grotesk", sans-serif; font-weight: 700; font-size: 46px; color: #ffffff; line-height: 1.05; }
.previa .botoes { display: flex; gap: 12px; }
.previa .botoes span { padding: 10px 20px; border-radius: 999px; font-size: 21px; font-weight: 600; }
.previa .tx { padding: 18px 24px 20px; }
.previa .tx .u { font-size: 24px; color: #6b7280; }
.previa .tx .t { font-size: 29px; font-weight: 600; color: #0a1826; margin-top: 4px; }
.lin { display: flex; align-items: center; gap: 10px; font-size: 31px; color: #1c4770; text-decoration: underline; padding: 6px 10px 2px; }
.lin svg { width: 30px; height: 30px; }
.chips { position: absolute; left: 0; top: 590px; width: 960px; display: grid; grid-template-columns: 1fr 1fr; gap: 16px; }
.chip { display: flex; align-items: center; gap: 16px; padding: 22px 24px; border-radius: 20px; background: #ffffff; box-shadow: 0 0 0 1px #e3e6eb, 0 14px 30px rgba(14,42,71,0.08); font-size: 30px; font-weight: 600; color: #0e2a47; }
.chip i { width: 52px; height: 52px; border-radius: 50%; background: #157347; color: #ffffff; display: flex; align-items: center; justify-content: center; flex: 0 0 auto; }
.chip i svg { width: 30px; height: 30px; }
"""
    c1 = f"""        <div class="miolo" id="m-a">
          <div class="topo"><div class="etiqueta"><span class="num">{ICO["zap"]}</span>Todo dia no WhatsApp</div><div class="titulo">Aí você manda <em>30 fotos soltas...</em></div></div>
          <div class="palco"><div class="camera" id="cam-a">
            <div class="chat cartao">
              <div class="chat-topo"><span class="avatar">JP</span><div><div class="quem">Juliana Prado</div><div class="onde">WhatsApp</div></div></div>
              <div class="chat-corpo">
                <div class="recebe" id="per-1">Oi! Tem foto do seu trabalho?</div>
                <div class="manda" id="fotos"><div class="grade-fotos">{fotos}</div><span class="mais" id="mais" data-layout-allow-overlap>+21</span></div>
                <div class="recebe" id="per-2">E qual é o endereço? Abre que horas?</div>
              </div>
            </div>
          </div></div>
        </div>"""
    c2 = f"""        <div class="miolo" id="m-b">
          <div class="topo"><div class="etiqueta"><span class="num">{ICO["link"]}</span>Com um site</div><div class="titulo">Você manda <em>um link só.</em></div></div>
          <div class="palco"><div class="camera" id="cam-b">
            <div class="chat cartao" style="height:560px">
              <div class="chat-topo"><span class="avatar">JP</span><div><div class="quem">Juliana Prado</div><div class="onde">WhatsApp</div></div></div>
              <div class="chat-corpo">
                <div class="manda" id="link">
                  <div class="previa"><div class="img"><div class="barra-site"><i></i><i></i><i></i></div><div class="h">Seu negócio</div><div class="botoes"><span style="background:#ffffff;color:#0e2a47">Ver trabalhos</span><span style="background:#157347;color:#ffffff">WhatsApp</span></div></div><div class="tx"><div class="u">seunegocio.com.br</div><div class="t">Trabalhos, serviços e contato</div></div></div>
                </div>
              </div>
            </div>
            <div class="chips">
              <div class="chip" id="chip-1"><i>{ICO["check"]}</i>Fotos do trabalho</div>
              <div class="chip" id="chip-2"><i>{ICO["check"]}</i>Serviços</div>
              <div class="chip" id="chip-3"><i>{ICO["check"]}</i>Endereço e horário</div>
              <div class="chip" id="chip-4"><i>{ICO["check"]}</i>Botão do WhatsApp</div>
            </div>
          </div></div>
        </div>"""
    cenas = [("c-a", t1, t2, c1), ("c-b", t2, CF, c2)]
    js = f"""
entra("#c-a", {r3(t1 - 0.1)}); camera("#cam-a", {r3(t1)}, {r3(t2)});
tl.fromTo("#per-1", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: O }}, {r3(t1 + 2 * B)});
tl.fromTo("#fotos", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, {r3(t1 + 4 * B)});
tl.fromTo("#fotos .foto", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.25, ease: "back.out(2)", stagger: 0.09 }}, {r3(t1 + 4 * B)});
tl.fromTo("#mais", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25 }}, {r3(t1 + 4 * B + 0.9)});
tl.fromTo("#per-2", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: O }}, {r3(t1 + 8 * B)});
sai("#m-a", {r3(t2 - 0.23)});

entra("#c-b", {r3(t2 - 0.1)}); camera("#cam-b", {r3(t2)}, {r3(CF)});
tl.fromTo("#link", {{ opacity: 0, y: 30, scale: 0.96 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.45, ease: O }}, {r3(t2 + 2 * B)});
tl.fromTo("#c-b .chip", {{ opacity: 0, y: 24 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: O, stagger: {r3(B)} }}, {r3(t2 + 5 * B)});
tl.fromTo("#c-b .chip i", {{ scale: 0 }}, {{ scale: 1, duration: 0.35, ease: "back.out(2.2)", stagger: {r3(B)} }}, {r3(t2 + 5 * B + 0.1)});
"""
    sfx = [("impact-bass-1", 0.05, 0.16), ("whoosh", C1 - 0.1, 0.16),
           ("pop", t1 + 2 * B + 0.05, 0.1), ("pop", t1 + 4 * B + 0.1, 0.12), ("pop", t1 + 8 * B + 0.05, 0.1),
           ("whoosh", t2, 0.12), ("pop", t2 + 2 * B + 0.1, 0.12)]
    sfx += [("click", t2 + 5 * B + 0.15 + k * B, 0.2) for k in range(4)]
    sfx += [("whoosh", CF, 0.16), ("chime", CF + 1.1, 0.3)]
    return pagina("link", "Nortiq: um link só (Reels, 9:16)",
                  "Cliente pediu <em>foto do seu trabalho?</em>", "Veja até o fim.",
                  cenas, js, "Seu trabalho <em>num link só.</em>", ZAP_FIM, sfx, css)


ROTEIROS = {"sinais": (sinais, C1), "checklist": (checklist, C1), "link": (link, C1)}

if __name__ == "__main__":
    nomes = sys.argv[1:] or list(ROTEIROS)
    for nome in nomes:
        fazer, corte = ROTEIROS[nome]
        pasta = os.path.join(AQUI, nome)
        os.makedirs(os.path.join(pasta, "assets"), exist_ok=True)
        for item in ("fonts", "sfx"):
            shutil.copytree(os.path.join(BASE, item), os.path.join(pasta, "assets", item), dirs_exist_ok=True)
        for arq in ("gsap.min.js", "logo.png"):
            shutil.copy2(os.path.join(BASE, arq), os.path.join(pasta, "assets", arq))
        for arq in ("hyperframes.json", "package.json"):
            shutil.copy2(os.path.join(VIDEO, "instagram-9x16", arq), os.path.join(pasta, arq))
        with open(os.path.join(pasta, "index.html"), "w") as f:
            f.write(fazer())
        trilha = os.path.join(pasta, "assets", "trilha.wav")
        if not os.path.exists(trilha):
            subprocess.run([sys.executable, os.path.join(VIDEO, "trilha", "trilha_reels.py"), r3(corte), r3(DUR), trilha], check=True)
        print(f"{nome}: {pasta}")
