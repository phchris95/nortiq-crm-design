// Gera as lâminas dos carrosséis (1080x1350, PNG) a partir do carrosseis.html.
// Uso (na raiz do repositório): node redes/carrosseis/fotografar.js
// Saída: redes/carrosseis/png/<carrossel>-<n>.png
//   sinais-site-1..7 = "5 sinais de que o seu negócio precisa de um site"
//   nortiq-crm-1..7  = "O que o Nortiq CRM faz" (telas reais do sistema, as mesmas do site)
const path = require('path');
const { chromium } = require('playwright');

const CARROSSEIS = [['a', 'sinais-site'], ['b', 'nortiq-crm']];

(async () => {
  const pasta = __dirname;
  const navegador = await chromium.launch();
  const pagina = await navegador.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
  await pagina.goto('file://' + path.join(pasta, 'carrosseis.html'));
  await pagina.evaluate(() => document.fonts.ready);
  await pagina.waitForTimeout(500);
  for (const [letra, nome] of CARROSSEIS) {
    for (let i = 1; i <= 7; i++) {
      const el = await pagina.$('#' + letra + i);
      await el.screenshot({ path: path.join(pasta, 'png', `${nome}-${i}.png`) });
    }
  }
  await navegador.close();
})();
