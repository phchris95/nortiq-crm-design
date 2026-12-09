// Gravação do site da Salure no celular para o Reels "vitrine" (390 × 845, saída 852 × 1846).
// Uso: sirva o site com "python3 video/captura/servidor.py <pasta do site> 8771" e rode
// "NODE_PATH=$(npm root -g) node video/reels-vitrine-9x16/gravar.cjs 16.4 video/reels-vitrine-9x16/assets/site-celular.mp4".
// Sem a decoração de Natal (?natal=0): ela entra na cena das datas especiais, com outra gravação.
// Roteiro: página inicial, rolagem até os trabalhos (o carrossel anda duas vezes) e depois o Monte sua unha,
// onde a cliente escolhe formato, cor e acabamento ("a cliente já chega sabendo o que quer"), e o botão do WhatsApp.
// Para a cena do Natal, a mesma página inicial com a decoração: "... gravar.cjs natal 6 .../site-natal-celular.mp4".
const { gravar } = require('../captura/motor');
const NATAL = process.argv[2] === 'natal';
if (NATAL) process.argv.splice(2, 1);
const DUR = +(process.argv[2] || 16.4);
(async () => {
  if (NATAL) {
    // Só a página inicial com a guirlanda, as luzes e a neve (?natal=1 liga a decoração com o relógio falso)
    return gravar({
      nome: 'natal', url: 'http://127.0.0.1:8771/?natal=1', viewport: { width: 390, height: 845 }, dpr: 3, mobile: true, escala: '852:1846',
      duracao: DUR, saida: process.argv[3] || 'site-natal-celular.mp4', corToque: 'rgb(201,160,99)', acoes: [],
    });
  }
  await gravar({
    nome: 'celular', url: 'http://127.0.0.1:8771/?natal=0', viewport: { width: 390, height: 845 }, dpr: 3, mobile: true, escala: '852:1846',
    duracao: DUR, saida: process.argv[3] || 'site-celular.mp4', corToque: 'rgb(201,160,99)',
    acoes: [
      { t: 3.0, rolar: '#ftViewport', off: -250, dur: 1.0 },
      { t: 4.6, tocar: '#ftNext' },
      { t: 5.4, tocar: '#ftNext' },
      { t: 6.4, tocar: '#burger' },
      { t: 7.2, tocar: '#menu a[href="#monte-sua-unha"]' },
      { t: 7.8, real: 1300 },
      { t: 8.9, rolar: '#stage', off: -80, dur: 0.8 },
      { t: 10.1, tocar: 'label.chip:has(input[value=stiletto])' },
      { t: 10.7, tocar: 'button[data-tab=cor]' },
      { t: 11.1, tocar: '#colorSwatches > :nth-child(4)' },
      { t: 11.6, tocar: 'button[data-tab=acabamento]' },
      { t: 12.0, tocar: 'label.chip:has(input[value=francesinha])' },
      // "o botão do WhatsApp em todo canto": a página fica parada na unha montada (mais abaixo aparece o preço,
      // que não vai no vídeo); o vídeo marca o "Agendar" do topo e o botão redondo do canto, os dois abrem o WhatsApp.
      // "Clicou": só o toque aparece (o site não sai da página; a conversa do WhatsApp é montada no vídeo)
      { t: 15.3, js: 'window.__toque(340, 795, "rgb(201,160,99)")' },
    ],
  });
})().catch((e) => { console.error(e); process.exit(1); });
