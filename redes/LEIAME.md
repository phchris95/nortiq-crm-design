# Artes das redes da Nortiq

| Arquivo | Onde usar | Tamanho |
|---|---|---|
| `nortiq-youtube-perfil.png` | Foto de perfil do YouTube (e de outras redes) | 800 × 800 |
| `nortiq-youtube-banner.png` | Banner do canal do YouTube (o texto fica na área que aparece no celular, na TV e no computador) | 2560 × 1440 |
| `nortiq-capa-destaque.png` | Capa do destaque "Sites" no Instagram | 1080 × 1920 |

Feitas com o logo de `assets/logo-original.jpg`, o azul Nortiq e as fontes do padrão de vídeo (`video/ESTILO.md`).

## Carrosséis (`carrosseis/`)

- `carrosseis.html` tem os carrosséis, cada lâmina em 1080 × 1350 (4:5):
  - **5 sinais de que o seu negócio precisa de um site** (`png/sinais-site-1..7.png`);
  - **O que o Nortiq CRM faz** (`png/nortiq-crm-1..7.png`), com as telas reais do sistema, as mesmas do site nortiqtec.com.br (`img/crm-*.png`).
  - **Prazer, Nortiq** (`png/prazer-nortiq-1..5.png`), o post de apresentação para fixar no perfil.
- Para gerar de novo, na raiz do repositório: `node redes/carrosseis/fotografar.js`.
- Mesma identidade dos vídeos e stories: azul Nortiq, Space Grotesk e IBM Plex Sans. Nada importante a menos de 70px das bordas, porque a grade do perfil corta as laterais.

## Natal (`natal/`)

- `natal-2026.html` gera `nortiq-natal-2026.png` (1080 × 1350, post de Natal de 2026 do @nort.iq): a árvore é feita de "picos" empilhados, como o logo, com a estrela e as luzinhas em dourado claro.
- Para gerar de novo, na raiz do repositório: `node redes/natal/fotografar.js` (com `CHROMIUM=/caminho/do/chromium` se o Playwright não achar o navegador).
