# Vídeos do Nortiq: o padrão aprovado

Este é o estilo aprovado em 03/10/2026 para os vídeos de apresentação do Nortiq. Ele vale para o site, para o Instagram e para os próximos vídeos. Para um vídeo novo, parta destas pastas e deste guia: não comece do zero.

| Pasta ou arquivo | O que é |
|---|---|
| `site-16x9/` | Versão do site, 1920×1080, composição HyperFrames (`index.html`) com fontes, logo, trilha e efeitos em `assets/`. |
| `instagram-9x16/` | Versão do Instagram (Reels), 1080×1920, com o layout refeito para o celular. Usa os mesmos tempos e a mesma trilha. |
| `trilha/trilha.py` | Gera a trilha instrumental original e grava `assets/trilha.wav` nas duas versões. |
| `ambiente.sh` | Prepara a máquina: ffmpeg, numpy/scipy e o navegador do HyperFrames. |
| `renderizar.sh` | Confere, renderiza e finaliza as duas versões em `finais/`. |
| `finalizar.sh` | Ajusta o volume final do som para -16 LUFS. |
| `finais/` | Os vídeos prontos e a comparação com a primeira versão. |
| `portfolio-salure-9x16/` | Vídeo de site entregue para cliente (Salure), com a gravação do site numa janela de navegador. |
| `portfolio-salure-curto-9x16/` | A versão curta desse vídeo (13,3 s), para Reels curto e destaques. |
| `captura/` | Gravador de sites quadro a quadro (computador e celular), para os vídeos de portfólio. |
| `modelo-serralheria-9x16/` e `modelo-engenharia-9x16/` | Reels dos sites modelo (empresas fictícias, 22,8 s cada), feitos em 12/12/2026 para mostrar a profissionais da área como pode ser o site deles. A gravação de cada site sai do `gravar.cjs` da pasta. |
| `natal-salure-9x16/` | Vídeo do tema de Natal no site da Salure (22,8 s): o site decorado na janela, as cortesias da Nortiq (datas especiais por 6 meses a partir da compra, domínio e hospedagem no 1º ano) e o WhatsApp. A gravação sai do `gravar.cjs`. |
| `reels-vitrine-9x16/` | Reels do roteiro 2 ("vitrine", 36,8 s) com a voz do Paulo: o problema (status e Instagram) em fundo azul, o site da Salure num celular desenhado, o botão do WhatsApp, o Natal, a madrugada e a chamada "comenta VITRINE". `voz.py` corta a gravação e gera as legendas; `gravar.cjs` grava o site; a trilha sai do `trilha/trilha_reels.py`. A conversa do WhatsApp mostra a mensagem que o botão do site manda de verdade, e o preço do site não aparece. |
| `reels-conta-9x16/` | Reels do roteiro 3 ("a conta do dono de loja", 34,6 s) com a voz do Paulo: a conta de quem não volta, a ficha da cliente no CRM, o aviso de manutenção, a mensagem pronta para o WhatsApp, a agenda do técnico, o lembrete no celular e a chamada "comenta LOJA". Os dados são de exemplo (Casa do Aquecedor, Marta Oliveira). `gancho-b.sh` monta a versão com o gancho B, com alguns títulos do meio diferentes, usando o `gancho_b.py` (efeitos e trilha andam junto com a voz). |
| `reels-preco-9x16/` | Reels do roteiro 5 ("foi mesmo o preço?", 29,4 s) com a voz do Paulo: o relatório do mês do CRM, o que vendeu, o que perdeu e os motivos das perdas, e a chamada "comenta RELATÓRIO". Os valores são de exemplo. `gancho-b.sh` monta a versão com o gancho B, com alguns títulos do meio diferentes, usando o `gancho_b.py` (efeitos e trilha andam junto com a voz). |

| `reels-texto-9x16/` | Três Reels só com texto e música, sem voz (21,1 s cada): "3 sinais de que a sua loja precisa de um sistema" (`sinais`, chamada "comente LOJA"), "o que um bom site precisa ter" (`checklist`) e "um link só" (`link`), os dois de site com o WhatsApp no fim. O `montar.py` gera as três pastas (gancho no painel azul, miolo em cenas claras, encerramento azul; trilha do `trilha_reels.py` com a batida no fim do gancho) e o `renderizar.sh` confere, renderiza e finaliza. |
| `stories-lancamento-9x16/` | Os 8 stories do lançamento (PNG 1080×1920): véspera, "é hoje", o que a gente faz, o site da Salure, o Nortiq CRM, enquete, caixa de perguntas e WhatsApp. Os espaços vazios são para as figurinhas do Instagram. Gere com `node video/stories-lancamento-9x16/fotografar.js`. |

## Identidade (não mudar)

- **Cores:**
  - azul Nortiq `#0e2a47`, e os tons `#1c4770`, `#38689b`, `#8faac8` e `#dce4ee`;
  - fundo claro `#f7f8fa`;
  - textos `#0a1826` e `#4b5563`;
  - verde de "venda fechada" e do WhatsApp `#157347`.
- **Fontes:** Space Grotesk 700 nos títulos e nos números, IBM Plex Sans no resto. As fontes ficam em `assets/fonts` e não vêm da internet.
- **Logo:** o selo azul com o logo (`assets/logo.png`) e o nome "Nortiq" ao lado.
- **Telas:** cartões brancos com cantos arredondados e sombra leve, iguais aos do sistema. Use as telas e os dados de exemplo que já existem: Juliana Prado, Marta Oliveira, os técnicos Jefferson, Bruno e Diego. **Nunca mostre uma função que o sistema não tem.**
- **Público do CRM:** nos textos, o sistema é "para lojas" ou "para a sua loja". Não escreva o ramo (aquecedores, bombas, solar, hidráulica) em título, legenda ou hashtag; os dados de exemplo das telas podem continuar. Post para um ramo só, apenas quando o Paulo pedir (decisão de 05/12 e 11/12/2026).
- **Visual:** limpo e profissional. Fundo claro com duas manchas suaves de azul, sem exagero futurista.

## Roteiro: problema → organização → controle → resultado

| Tempo | Cena | Texto (título com o final em azul, depois a frase de apoio) | Tela |
|---|---|---|---|
| 0 a 2,2 s | Abertura (painel azul) | **Nortiq**. "**Gestão inteligente** para lojas de aquecedores e hidráulica." + os módulos | Logo, frase, módulos e uma prévia da tela de Orçamentos subindo por baixo |
| 2,2 a 5,6 s | Orçamentos | "Do orçamento à instalação, *tudo em um só lugar.*" Apoio: "Sem papel, planilha ou conversa perdida: cada orçamento na sua etapa." | Funil; a Juliana passa de Enviado para Negociando e para Venda fechada, com os totais contando |
| 5,6 a 8,9 s | Clientes | "Não perca o cliente *depois da venda.*" Apoio: "O histórico de cada cliente organizado, e o aviso da manutenção pronto no WhatsApp." | Ficha da Marta: equipamento, histórico, revisão em 5 dias, depois "Avisar no WhatsApp" e a mensagem |
| 8,9 a 11,1 s | Agenda | "Organize sua agenda. *Cada técnico sabe onde ir.*" Apoio: "Saiba exatamente o que precisa ser feito, com lembrete no celular." | Semana com os técnicos e o lembrete do Google Agenda no celular |
| 11,1 a 13,3 s | Metas | "Clareza sobre os *resultados da sua loja.*" Apoio: "Vendas, conversão e a meta do mês: quanto entrou e quanto falta." | Receita, conversão, instalações e a barra da meta |
| 13,3 a 16 s | Encerramento (painel azul) | **Nortiq**. "Gestão inteligente para sua loja." "CONHEÇA A NORTIQ" + `nortiqtec.com.br` | Logo e endereço |

**Regras do texto:**
- Fale do benefício para o lojista, não da função.
- A marca não fica presa ao ramo de hidráulica: o fim diz "para sua loja".
- No título, a parte do benefício aparece em azul (`<em>` no HTML).

## Ritmo e movimento

- **Duração e tempo:** 16 s em 108 BPM; um tempo da música dura 0,5556 s.
- **Cortes no tempo da música:** em 2,222, 5,556, 8,889, 11,111 e 13,333 s. Cenas novas ou outra duração pedem os cortes recalculados no novo tempo.
- **Abertura e fim:** o painel azul sobe para abrir a primeira cena e desce para o encerramento.
- **Entre as cenas claras:** a cena que sai desliza para a esquerda e some; a que entra vem da direita (no 9:16, de baixo).
- **Títulos:** entram palavra por palavra. Use `text-wrap: balance` para nenhuma linha ficar com uma palavra sozinha.
- **Telas:** cada uma tem um zoom lento de 3,5% a 4% durante a cena.
- **Números:** contam a partir do tempo do vídeo (funciona em qualquer quadro).
- **Ações no tempo da música:** o cartão pousa, o botão é tocado, a notificação chega.

## Som

- **Trilha:** original, gerada pelo `trilha/trilha.py`, sem direitos de terceiros.
  - Estilo "modern corporate / upbeat tech", 108 BPM, sem vocal.
  - Instrumentos: batida leve, baixo, arpejo discreto e um fundo suave.
  - A abertura não tem bateria; a batida entra no corte para Orçamentos e o fim resolve em Dó e some.
  - Volume no vídeo: `data-volume="0.22"`.
- **Efeitos:** biblioteca que vem com o HyperFrames (licença Pixabay, uso comercial livre).
  - **impact:** na abertura.
  - **whoosh:** em cada troca de cena.
  - **click:** ao pegar e soltar o cartão e no botão do WhatsApp.
  - **pop:** na "venda fechada" e na mensagem.
  - **notification:** no lembrete.
  - **sparkle:** na meta.
  - **chime:** no endereço.
  - Volumes entre 0,07 e 0,3: os efeitos ficam só um pouco acima da trilha.
  - Cada efeito começa um pouco antes do momento, para o pico cair na ação: whoosh 0,165 s antes, click 0,053 s, pop 0,122 s, notification 0,232 s, chime 0,421 s.
- **Final:** `finalizar.sh` leva o vídeo pronto a -16 LUFS.

## Formatos

- **Site (16:9):** o texto fica à esquerda (a partir de x 120, 680 px de largura) e a tela à direita (x 860 a 1800).
- **Instagram (9:16):**
  - **Zona segura:** o essencial fica entre y 250 e y 1600; em cima e embaixo ficam os botões e a legenda do Instagram.
  - **Distribuição:** o texto fica em cima (até y 700) e a tela embaixo (y 735 a 1600), com letras e cartões maiores.
  - **Ajustes:** o funil mostra três etapas, e o celular da agenda sobe por baixo.
  - **Primeiros segundos:** no primeiro quadro a marca já aparece, e a frase da abertura está inteira antes de 1 s.

## Vídeo de site entregue (portfólio)

Para mostrar no Instagram um site feito para um cliente. O primeiro é o da Salure (`portfolio-salure-9x16/`, 22,8 s), feito em 09/10/2026.

- **Modelo:** em cima, a assinatura (selo, "Nortiq" e "Novo site no ar"), o título com o nome do cliente em azul e uma frase sobre o projeto. No meio, uma janela de navegador (960 × 600, 16:10) com o endereço do site e a gravação dele rodando. Embaixo, três recursos do site, que acendem quando aparecem na gravação, e "Criado pela Nortiq · nortiqtec.com.br".
- **Tempos (108 BPM):** abertura no painel azul até 2,222 s, com a página inicial do site subindo por baixo; o modelo com a gravação até 20,0 s (8 compassos); encerramento "Seu negócio também pode ter um site assim." com "Chame no WhatsApp" e o número da Nortiq, (11) 93472-7720, até 22,778 s. O fim leva ao WhatsApp, e não ao `nortiqtec.com.br`, porque o site só fala do sistema, e não da criação de sites (decidido em 01/12/2026). A trilha dessa duração sai do `trilha/trilha_portfolio.py`.
- **Gravação do site:** com o `captura/` (veja o começo de cada arquivo). Ele grava quadro a quadro com o relógio da página controlado, então a rolagem, as animações e o vídeo do site saem lisos. O computador grava em 1280 × 800 e sai em 1440 × 900; o celular grava em 390 × 845 e sai em 852 × 1846. Os cliques aparecem com o cursor do próprio site ou com um toque dourado.
- **Na composição:** a seção do modelo fica sem `data-start` (o `<video>` tem o próprio tempo e o `data-media-start` diz de onde a gravação começa). Os cliques do som caem nos cliques da gravação: tempo do vídeo = tempo da gravação + 1,522 s.
- **Versão curta (Reels curto e destaques):** `portfolio-salure-curto-9x16/`, 13,3 s em 6 compassos. Mostra a página inicial e, depois da cortina do próprio site, o Monte sua unha; o encerramento entra em 11,111 s. Trilha em `trilha/trilha_portfolio_curto.py`.
- **Renderizar:** dentro da pasta, `$HF check` e `$HF render -o renders/nortiq-<pasta>.mp4`, depois `bash video/finalizar.sh` para `finais/`.
- **Trilha de outra duração:** o fim da música começa 1,1 s antes do fim (`DUR - 1.1`); não deixe um tempo fixo, senão a música abaixa antes da hora.

## Vídeo de site modelo (empresa fictícia)

Para falar com profissionais de um ramo (serralheria, engenharia...) mostrando um site modelo feito pela Nortiq com uma empresa inventada (`previas/`). Os primeiros são `modelo-serralheria-9x16/` e `modelo-engenharia-9x16/`, de 12/12/2026.

- **Mesmo modelo e mesmos tempos do vídeo de portfólio**, com a mesma trilha. O que muda:
  - a assinatura diz "Site modelo" (ponto azul, e não o verde de "no ar");
  - o título fala com o profissional: "Serralheria: *seu site pode ser assim.*";
  - a frase de apoio começa com "Um exemplo com empresa fictícia." e diz o que o cliente faz no site;
  - a barra do navegador não mostra endereço, porque o site modelo não tem domínio: mostra "Site modelo · serralheria";
  - o rodapé diz "Criado pela Nortiq · empresa fictícia, só de exemplo";
  - o nome da empresa inventada não aparece nos textos do vídeo (só no próprio site gravado, que tem a faixa "Site modelo feito pela Nortiq · empresa fictícia");
  - o fim chama o profissional: "Sua serralheria também pode ter um site assim." e o WhatsApp da Nortiq.
- **Gravação:** o site modelo não tem cursor próprio, então o `gravar.cjs` põe uma setinha que segue o mouse. Os botões de WhatsApp não são clicados (abririam outra página): o mouse só passa por cima. Texto de formulário é digitado letra por letra com ações `js`.

## Como montar um vídeo novo

1. Prepare a máquina com `source video/ambiente.sh`.
2. Copie `site-16x9/` e `instagram-9x16/` para pastas novas, ou edite as atuais. Troque os textos e as telas no `index.html`, mantendo as classes e o sistema de tempos do fim do arquivo (`entra`, `sai`, `camera`).
3. Se mudar a duração ou o tempo da música, ajuste `BPM`, `DUR` e a harmonia em `trilha/trilha.py`. Depois rode `python3 video/trilha/trilha.py` e reposicione os efeitos (`<audio>` no fim da composição).
4. Confira cada versão:
   - `$HF check`, dentro da pasta, tem que dar 0 erros;
   - `$HF snapshot --at 1,3,6,9.5,12,15` gera os quadros para olhar.
5. Renderize e finalize as duas versões com `bash video/renderizar.sh`.
6. Compare com o vídeo anterior em `finais/` antes de mostrar.

**Cuidados que já resolvemos:**
- `gsap.min.js` e as fontes ficam locais, porque o CDN pode estar bloqueado.
- O catálogo de músicas do HyperFrames precisa de conta na HeyGen, por isso a trilha é gerada.
- Elementos que se sobrepõem de propósito (a conversa do WhatsApp por cima do botão) levam `data-layout-allow-overlap`.
