// Gera os stories do lançamento (1080x1920, PNG) a partir do stories.html.
// Uso (na raiz do repositório): node video/stories-lancamento-9x16/fotografar.js
// Saída: video/stories-lancamento-9x16/png/nortiq-story-<n>-<nome>.png
// Os espaços vazios ficam para as figurinhas do Instagram (contagem regressiva, enquete, perguntas e link).
const path = require('path');
const { chromium } = require('playwright');

const NOMES = ['vespera', 'chegou', 'o-que-fazemos', 'site-salure', 'nortiq-crm', 'enquete', 'perguntas', 'whatsapp'];

(async () => {
  const pasta = __dirname;
  const navegador = await chromium.launch();
  const pagina = await navegador.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await pagina.goto('file://' + path.join(pasta, 'stories.html'));
  await pagina.evaluate(() => document.fonts.ready);
  await pagina.waitForTimeout(500);
  for (let i = 0; i < NOMES.length; i++) {
    const el = await pagina.$('#s' + i);
    await el.screenshot({ path: path.join(pasta, 'png', `nortiq-story-${i}-${NOMES[i]}.png`) });
  }
  await navegador.close();
})();
