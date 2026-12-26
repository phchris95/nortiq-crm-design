# Prévias para vender sites

Um site de exemplo por ramo, que a gente preenche com os dados do Google de quem ainda não tem site. O Paulo manda o link no WhatsApp ("fiz uma prévia de como ficaria o site de vocês") antes de a pessoa comprar.

## Modelos

- `nail-designer/modelo.html`: nail designer. Para cada cliente, troque só o bloco `DADOS` no começo do script: nome, ramo e bairro, frase, WhatsApp, Instagram, nota e número de avaliações do Google, endereço, horários, serviços, trabalhos e as avaliações.

- `cota-zero-engenharia/index.html`: site de portfólio de engenharia civil com empresa fictícia (Cota Zero Engenharia), feito em 12/12/2026 para o Instagram ("mais um site no ar"), sem dizer que é cliente. Os serviços seguem os de um escritório de engenharia consultiva (plano de reforma pela NBR 16280, ART, laudos, consultoria e terraplanagem), com outro nome, outro logo e outra estrutura: topo com o corte desenhado de um prédio, uma casa e um terreno; diagnóstico rápido (a pessoa escolhe a situação e vê por onde começar); índice de serviços; pranchas de obras desenhadas, com carimbo; dúvidas; e um formulário que monta a mensagem do WhatsApp. As obras são desenhos, porque as fotos que temos são de obras reais de outra empresa.
- `rebite-serralheria/index.html`: site de portfólio de serralheria com empresa fictícia (Rebite Serralheria), feito em 12/12/2026. Estrutura própria, diferente da prévia da FSP (que é um negócio real e fica guardada no repositório particular): o centro do site é o "Monte o seu portão", onde a pessoa escolhe tipo, desenho e cor, vê o portão desenhado na hora e já tem a mensagem do orçamento pronta. Depois vêm plaquetas de serviços com rebite, a linha de solda do passo a passo, os acabamentos e a região atendida. Tudo em desenho, sem fotos.
- Sites de portfólio com empresa fictícia: a faixa de cima diz "Site modelo feito pela Nortiq · empresa fictícia", o rodapé repete que a empresa é fictícia, e os botões de WhatsApp vão para a Nortiq ("Vi o site modelo... e quero um site assim"). Nada de foto de obra ou trabalho de empresa real.

## Padrão das prévias (escolhido pelo Paulo em 26/12/2026)

Toda prévia nova sai com estes itens. O resto da estrutura continua mudando de um site para outro (regra abaixo).

1. **Vitrine no topo:** os trabalhos do cliente numa vitrine que troca a foto com efeito de cinema (a nova chega desfocada e se ajusta, a antiga sai). Troca ao tocar numa miniatura, ao tocar na foto ou ao arrastar para o lado, e passa sozinha (com a barrinha de tempo na miniatura) até o primeiro toque. Junto com a foto mudam a etiqueta com o nome do trabalho, o brilho atrás da foto e a palavra gigante vazada no fundo, na cor de cada trabalho. A moldura, as cores e as letras da vitrine vêm da arte do cliente.
2. **Títulos que sobem linha por linha,** de trás de uma máscara, quando aparecem na tela.
3. **Fotos que abrem como cortina** quando aparecem (uma vez só).
4. **WhatsApp grande embaixo:** no celular, uma barra verde larga perto do polegar ("Pedir orçamento no WhatsApp"), que some quando o bloco de contato está na tela.
5. **Menu curto:** no máximo 4 itens e uma ação principal.
6. **Site leve:** fotos em WebP e a foto do topo carregando primeiro.
7. **Avaliações do Google:** a nota em destaque (ex.: "★ 4,9 · 87 avaliações no Google"), de 3 a 6 comentários escolhidos, copiados do perfil do Google do cliente, e o botão "Avalie a gente no Google", que abre a tela de avaliar. No site vendido entra também o mapa do Google com a nota e o total ao vivo (Maps Embed, grátis). Os comentários copiados não mudam sozinhos: troque quando o cliente pedir. Pelas regras do Google, comentários que vêm pela API não podem ser guardados; a ficha automática do Google (Places UI Kit) fica como opção para quem quiser, cobrada por abertura. **Lugar:** as avaliações ficam na parte de baixo do site, logo antes do contato. Nada de nota do Google no topo: nem selo em cima da foto, nem nota embaixo do título, nem faixa de números logo depois do topo (o Paulo achou estranho e feio, 26/12/2026).

Sempre: **nada prende ou desvia a rolagem** (o Paulo não gosta de trava; o arrastar da vitrine é só para o lado e a página continua rolando), e quem deixa o celular em "reduzir movimento" vê tudo parado, sem a vitrine passar sozinha. As fotos aparecem inteiras, com a própria foto desfocada em volta quando o formato é outro.

## Regras

- **Estrutura e arte:** cada projeto tem a sua estrutura. Não repita o mesmo esqueleto trocando só a cor, o logo e o ramo (pedido do Paulo em 12/12/2026). O que fica de um site para outro é o cuidado: botões grandes, WhatsApp sempre à mão, menu fixo, site leve e bom no celular. O que muda conforme o ramo: o visual da vitrine do topo, a ordem das seções, fundo claro ou escuro, e o jeito de mostrar os trabalhos (carrossel, galeria com filtro, abas por serviço, antes e depois, passo a passo). Antes de começar, olhe as prévias e modelos já feitos e escolha outro caminho. A arte vem do cliente: cores, letras, logo e detalhes. Quando o Paulo comenta a arte do cliente, é para registrar o padrão; não mude uma prévia que ele aprovou sem ele pedir.
- **Menu fixo:** fica sólido assim que a página desce, para nada passar por baixo do logo nem dos botões. Nenhum texto encosta em desenho, selo ou botão.

- A faixa azul de cima ("Prévia feita pela Nortiq") fica em toda prévia, até a venda.
- Avaliações, fotos e dados vêm do perfil do Google da própria cliente. Nada inventado numa prévia de verdade.
- O modelo está com dados fictícios (Ateliê Camélia). Os desenhos das pontinhas são só para o exemplo; numa prévia de verdade entram as fotos da cliente.
- Onde publicar as prévias de verdade ainda está para decidir (a ideia é uma conta da Nortiq, não a conta perdida do Netlify da Salure).
