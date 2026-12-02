// Gravação do site da Salure com o tema de Natal, para a janela do vídeo (1280 × 800, saída 1440 × 900).
// Uso: sirva o site com "python3 video/captura/servidor.py <pasta do site> 8771" e rode
// "NODE_PATH=$(npm root -g) node video/natal-salure-9x16/gravar.cjs 14.6 video/natal-salure-9x16/assets/site-natal.mp4".
// O ?natal=1 liga a decoração mesmo com o relógio falso da gravação.
const { gravar } = require('../captura/motor');
const CURSOR = '.cursor{width:16px!important;height:16px!important;margin:-8px 0 0 -8px!important;box-shadow:0 0 0 2px rgba(28,14,18,.35)}.cursor-ring{border-width:2px!important;border-color:rgba(201,160,99,.9)!important}';
const DUR = +(process.argv[2] || 14.6);
(async () => {
  await gravar({
    nome: 'natal', url: 'http://127.0.0.1:8771/?natal=1', viewport: { width: 1280, height: 800 }, dpr: 1.5, escala: '1440:900',
    duracao: DUR, saida: process.argv[3] || 'site-natal.mp4', mouseInicial: { x: 980, y: 640 },
    antes: (page) => page.addStyleTag({ content: CURSOR }),
    acoes: [
      // abertura com a guirlanda, as bolas penduradas e a neve; o mouse passeia devagar
      { t: 4.6, mover: [760, 470], dur: 1.6 },
      // Serviços: a guirlanda também aparece no alto das outras páginas
      { t: 7.4, mover: '.nav-links a[href="#servicos"]', dur: 0.9 },
      { t: 8.5, clicar: true },
      { t: 9.1, real: 900 },
      { t: 11.2, mover: [1080, 360], dur: 1.2 },
    ],
  });
})().catch((e) => { console.error(e); process.exit(1); });
