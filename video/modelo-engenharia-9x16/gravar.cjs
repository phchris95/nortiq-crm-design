// Gravação do site modelo de engenharia (Cota Zero, empresa fictícia) para a janela do vídeo (1280 × 800, saída 1440 × 900).
// Uso: sirva o site com "python3 video/captura/servidor.py previas/cota-zero-engenharia 8772" e rode
// "NODE_PATH=$(npm root -g) node video/modelo-engenharia-9x16/gravar.cjs 18.5 video/modelo-engenharia-9x16/assets/site-computador.mp4".
// O site não tem cursor próprio: a gravação põe uma setinha que segue o mouse (só no vídeo).
// O formulário é preenchido letra por letra; o botão do formulário só monta a mensagem (não sai do site).
const { gravar } = require('../captura/motor');
const DUR = +(process.argv[2] || 18.5);

const SETA = `(() => {
  const d = document.createElement('div');
  d.innerHTML = '<svg width="26" height="34" viewBox="0 0 26 34"><path d="M2 2v26l7-6.5 4.6 10 4.4-2-4.6-9.8H23z" fill="#fff" stroke="#111" stroke-width="2" stroke-linejoin="round"/></svg>';
  d.style.cssText = 'position:fixed;left:0;top:0;z-index:2147483646;pointer-events:none;filter:drop-shadow(0 2px 3px rgba(0,0,0,.35))';
  document.documentElement.appendChild(d);
  addEventListener('mousemove', (e) => { d.style.transform = 'translate(' + (e.clientX - 2) + 'px,' + (e.clientY - 2) + 'px)'; }, { capture: true, passive: true });
})()`;
const opcao = (texto) => ({ sel: '.opcao', texto });

// Digita um texto num campo, uma letra a cada "passo" segundos, a partir de t0
function digitar(id, texto, t0, passo = 0.045) {
  const acoes = [{ t: t0 - 0.01, js: `document.getElementById('${id}').focus()` }];
  for (let i = 1; i <= texto.length; i++) {
    acoes.push({ t: +(t0 + i * passo).toFixed(3), js: `document.getElementById('${id}').value = ${JSON.stringify(texto.slice(0, i))}` });
  }
  return acoes;
}

(async () => {
  await gravar({
    nome: 'engenharia', url: 'http://127.0.0.1:8772/', viewport: { width: 1280, height: 800 }, dpr: 1.5, escala: '1440:900',
    duracao: DUR, saida: process.argv[3] || 'site-computador.mp4', mouseInicial: { x: 980, y: 600 }, corToque: 'rgb(226,98,43)',
    antes: (page) => page.evaluate(SETA),
    acoes: [
      // início: o título e o corte desenhado do prédio
      { t: 1.4, mover: [820, 470], dur: 1.0 },
      { t: 2.6, rolar: 300, dur: 1.2 },
      // diagnóstico rápido: a pessoa escolhe a situação e o site mostra por onde começar
      { t: 4.6, rolar: '#diagnostico', off: 60, dur: 1.2 },
      { t: 6.0, mover: opcao('Apareceu trinca'), dur: 0.7 },
      { t: 6.8, clicar: true },
      { t: 7.6, mover: opcao('Vou construir'), dur: 0.6 },
      { t: 8.3, clicar: true },
      // pranchas das obras
      { t: 9.2, rolar: '#obras', off: 60, dur: 1.3 },
      { t: 9.4, mover: [900, 560], dur: 1.1 },
      { t: 10.6, roda: 560, dur: 1.3 },
      // contato: o formulário monta a mensagem para o WhatsApp
      { t: 12.0, rolar: '#form', off: -150, dur: 1.1 },
      { t: 12.5, mover: '#f-nome', dur: 0.7 },
      ...digitar('f-nome', 'Marina', 13.2),
      { t: 13.55, mover: '#f-local', dur: 0.4 },
      ...digitar('f-local', 'Pinheiros', 14.0),
      { t: 14.5, mover: '#f-tipo', dur: 0.4 },
      { t: 15.0, js: "document.getElementById('f-tipo').selectedIndex = 1" },
      { t: 15.15, mover: '#f-msg', dur: 0.4 },
      ...digitar('f-msg', 'Apareceu uma trinca na sala.', 15.6, 0.03),
      { t: 16.5, mover: { sel: '#form button', texto: 'Montar mensagem' }, dur: 0.45 },
      { t: 17.05, clicar: true },
    ],
  });
})().catch((e) => { console.error(e); process.exit(1); });
