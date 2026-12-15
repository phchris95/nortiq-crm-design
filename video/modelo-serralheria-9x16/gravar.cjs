// Gravação do site modelo de serralheria (Rebite, empresa fictícia) para a janela do vídeo (1280 × 800, saída 1440 × 900).
// Uso: sirva o site com "python3 video/captura/servidor.py previas/rebite-serralheria 8771" e rode
// "NODE_PATH=$(npm root -g) node video/modelo-serralheria-9x16/gravar.cjs 18.5 video/modelo-serralheria-9x16/assets/site-computador.mp4".
// O site não tem cursor próprio: a gravação põe uma setinha que segue o mouse (só no vídeo).
// Os botões de WhatsApp não são clicados (abririam outra página): o mouse só passa por cima.
const { gravar } = require('../captura/motor');
const DUR = +(process.argv[2] || 18.5);

const SETA = `(() => {
  const d = document.createElement('div');
  d.innerHTML = '<svg width="26" height="34" viewBox="0 0 26 34"><path d="M2 2v26l7-6.5 4.6 10 4.4-2-4.6-9.8H23z" fill="#fff" stroke="#111" stroke-width="2" stroke-linejoin="round"/></svg>';
  d.style.cssText = 'position:fixed;left:0;top:0;z-index:2147483646;pointer-events:none;filter:drop-shadow(0 2px 3px rgba(0,0,0,.35))';
  document.documentElement.appendChild(d);
  addEventListener('mousemove', (e) => { d.style.transform = 'translate(' + (e.clientX - 2) + 'px,' + (e.clientY - 2) + 'px)'; }, { capture: true, passive: true });
})()`;
const op = (nome, valor) => `label.op:has(input[name=${nome}][value=${valor}])`;

(async () => {
  await gravar({
    nome: 'serralheria', url: 'http://127.0.0.1:8771/', viewport: { width: 1280, height: 800 }, dpr: 1.5, escala: '1440:900',
    duracao: DUR, saida: process.argv[3] || 'site-computador.mp4', mouseInicial: { x: 900, y: 560 }, corToque: 'rgb(225,70,44)',
    antes: (page) => page.evaluate(SETA),
    acoes: [
      // início: o título "Monte o seu portão aqui." e o cordão de solda
      { t: 1.6, mover: [850, 418], dur: 1.0 },
      // desce até o montador de portão
      { t: 2.9, rolar: '#monte', off: -16, dur: 1.2 },
      { t: 4.3, mover: op('tipo', 'deslizante'), dur: 0.7 },
      { t: 5.1, clicar: true },
      { t: 5.7, mover: op('desenho', 'grade'), dur: 0.6 },
      { t: 6.4, clicar: true },
      { t: 7.0, mover: op('cor', 'bronze'), dur: 0.6 },
      { t: 7.7, clicar: true },
      { t: 8.4, mover: op('tipo', 'pivotante'), dur: 0.7 },
      { t: 9.2, clicar: true },
      { t: 9.8, mover: op('desenho', 'vazado'), dur: 0.6 },
      { t: 10.5, clicar: true },
      { t: 11.1, mover: op('cor', 'branco'), dur: 0.6 },
      { t: 11.8, clicar: true },
      // a mensagem pronta e o botão do orçamento
      { t: 12.3, roda: 300, dur: 0.7 },
      { t: 13.05, mover: { sel: '#config a.btn', texto: 'Pedir orçamento' }, dur: 0.7 },
      // serviços e etapas
      { t: 14.7, rolar: '#servicos', off: 40, dur: 1.3 },
      { t: 14.9, mover: [1080, 520], dur: 1.1 },
      { t: 16.6, rolar: '#como', off: 0, dur: 1.4 },
    ],
  });
})().catch((e) => { console.error(e); process.exit(1); });
