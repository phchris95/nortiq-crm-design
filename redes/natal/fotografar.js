// Gera a arte de Natal (1080x1350, PNG) a partir do natal-2026.html.
// Uso (na raiz do repositório): node redes/natal/fotografar.js
const path = require('path');
const { chromium } = require('playwright');

(async () => {
  const pasta = __dirname;
  const opcoes = process.env.CHROMIUM ? { executablePath: process.env.CHROMIUM } : {};
  const navegador = await chromium.launch(opcoes);
  const pagina = await navegador.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
  await pagina.goto('file://' + path.join(pasta, 'natal-2026.html'));
  await pagina.evaluate(() => document.fonts.ready);
  await pagina.waitForTimeout(300);
  await (await pagina.$('#natal')).screenshot({ path: path.join(pasta, 'nortiq-natal-2026.png') });
  await navegador.close();
})();
