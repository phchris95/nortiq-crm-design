// Gera as lâminas dos carrosséis (1080x1350, PNG) a partir do carrosseis.html.
// Uso (na raiz do repositório): node redes/carrosseis/fotografar.js
// Saída: redes/carrosseis/png/<carrossel>-<n>.png
//   sinais-site-1..7 = "5 sinais de que o seu negócio precisa de um site"
//   nortiq-crm-1..7  = "O que o Nortiq CRM faz" (telas reais do sistema, as mesmas do site)
//   prazer-nortiq-1..5 = "Prazer, Nortiq" (post de apresentação, para fixar no perfil)
const path = require('path');
const { chromium } = require('playwright');

const CARROSSEIS = [['a', 'sinais-site', 7], ['b', 'nortiq-crm', 7], ['c', 'prazer-nortiq', 5]];

(async () => {
  const pasta = __dirname;
  const navegador = await chromium.launch();
  const pagina = await navegador.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
  await pagina.goto('file://' + path.join(pasta, 'carrosseis.html'));
  await pagina.evaluate(() => document.fonts.ready);
  await pagina.waitForTimeout(500);
  for (const [letra, nome, total] of CARROSSEIS) {
    for (let i = 1; i <= total; i++) {
      const el = await pagina.$('#' + letra + i);
      await el.screenshot({ path: path.join(pasta, 'png', `${nome}-${i}.png`) });
    }
  }
  await navegador.close();
})();
