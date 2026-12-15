# Roteiros da semana (Instagram @nort.iq)

Toda segunda de manhã uma tarefa agendada procura vídeos curtos que viralizaram no nosso nicho, assiste aos melhores cena por cena e escreve roteiros novos para o Paulo gravar. O resultado fica em `roteiros-da-semana.html`, publicado como página em https://claude.ai/artifact/QabYTNrc1RXYSb559rC17h.

## Passo a passo da rotina

1. **Créditos da vidIQ** (`vidiq_balance`): o plano dá 150 por mês e renova no dia 1º. Gaste no máximo 35 por semana e nunca mais que o saldo dividido pelas segundas que faltam até a renovação (com 42 créditos e 4 segundas, uns 10 por semana).
   - Uma busca (`vidiq_instagram_tiktok_outlier_search`) custa 5.
   - Cada vídeo assistido (`vidiq_watch_shortform_content`) custa 10.
   - Com menos de 25 créditos, faça a busca e assista a um vídeo só. Com menos de 15, só a busca, e avise.
   - Se a execução automática não puder gastar crédito, use o que as buscas anteriores já trouxeram, sem gastar nada, e avise o Paulo.
2. **Busca:** Reels e TikToks em português (`descriptionLanguage: ["pt"]`), últimos 30 dias. Alterne o assunto a cada semana:
   - **Site:** donos de pequenos negócios locais no Brasil (salões, nail designers, barbearias, clínicas, confeitarias, prestadores de serviço). Ângulos: site, Google, WhatsApp, agenda cheia, fotos, avaliações, datas especiais.
   - **CRM:** fale com o **dono de loja** em geral, sem citar um ramo só (decisão do Paulo em 05/12/2026, repetida em 11/12/2026). O sistema é **"para lojas"** ou **"para a sua loja"**. Não escreva "aquecedor", "aquecedores", "bombas", "pressurizadores", "aquecimento solar" nem "hidráulica" em roteiro, post, carrossel, story, legenda, hashtag ou resposta do direct. As lojas de aquecedor ficam para a prospecção direta, que o Paulo faz; um post para um ramo só sai quando ele pedir. Ângulos: orçamento esquecido, cliente que some, manutenção e garantia, técnico na rua, estoque em planilha.
3. **Escolha** 2 ou 3 vídeos que tenham muito mais views que a média do perfil e que o Paulo consiga fazer: falando para a câmera, tela gravada ou voz por cima de animação. Não repita os perfis da lista abaixo.
4. **Roteiros:** escreva dois, cada um com **dois ganchos** (A e B): só a primeira frase muda, o resto do vídeo é igual.
   - Um com o Paulo falando para a câmera.
   - Um só com a voz dele, por cima de uma animação que a gente monta no padrão de `video/ESTILO.md`.
   - Copie a estrutura que funcionou (gancho, ritmo, chamada final), nunca o texto nem o vídeo de outra pessoa.
   - **Falas no jeito de conversa:** como quem fala com um amigo, não texto escrito. Frases curtas e soltas, com "né", "ó", "olha", "pois é", "aí", "tipo" onde cair natural, e perguntas que a pessoa responderia de cabeça. Fuja de frases certinhas e simétricas ("Só divulga no status? Então só vê quem tem o seu número" soa escrito; "Olha, se você só divulga no status, quem vê é só quem já te conhece" soa falado), de palavras difíceis ("negociação", "objeção") e de listas longas. Leia em voz alta antes de entregar: se a língua enrolar, reescreva. Diga ao Paulo que ele pode trocar qualquer palavra pelo jeito dele.
5. **Página:** se o Paulo ainda não gravou os roteiros da semana anterior, mantenha-os e acrescente os novos com a numeração seguinte. Senão, troque os roteiros, os dados e a seção "Por que esses vídeos deram certo" em `roteiros-da-semana.html`. Mantenha o visual e o botão "Ler gravando". Publique no mesmo endereço.
6. **Registro:** acrescente os perfis usados na lista abaixo. Faça commit e push na branch de trabalho.
7. **Aviso:** mande uma notificação para o celular com o nome dos dois roteiros.
8. **Nada de postar:** não poste nem agende nada no Metricool sem o "sim" do Paulo.

## Reels de teste (Trial Reels)

O Paulo decidiu usar em 05/12/2026. O Reels de teste aparece só para quem não segue o perfil; depois de umas 24 horas mostra os números, e em até 72 horas o Instagram pode levar a melhor versão para os seguidores.

- **Status no @nort.iq:** ainda não confirmado. O Instagram pode pedir um mínimo de seguidores. Atualize esta linha quando souber.
- **Se estiver liberado:** agende as versões A e B do mesmo vídeo no Metricool com `instagramData.type = "TRIAL_REEL"`. A que for melhor vai para os seguidores.
- **Se ainda não estiver** (o Paulo não vê a opção no app ou o Metricool recusa o `TRIAL_REEL`): poste a versão A como Reels normal, como antes, e tente de novo no próximo vídeo.
- **Posts com colaboração** (por exemplo, com a @salurenail) continuam como Reels normal: o Reels de teste não aceita colaboradores.

## O que a Nortiq oferece (só fale disso)

O perfil @nort.iq vende os dois serviços abaixo. Mais para frente entram automações e agentes de IA; até lá, não fale deles.

### Site

- Site para pequenos negócios, com os trabalhos, os serviços e o botão do WhatsApp. Exemplo real: salurenail.com.br, da Salure Nails Design (@salurenail).
- **Datas especiais:** decoração de cortesia nos 6 primeiros meses, contados da compra do site.
- **Domínio e hospedagem:** por nossa conta no primeiro ano; depois, o domínio fica por conta do cliente.
- **Contato:** WhatsApp (11) 93472-7720 e o direct do @nort.iq.
- O preço (R$600) não vai no vídeo; o Paulo passa no direct ou no WhatsApp.
- **Não prometa (site):**
  - primeiro lugar no Google;
  - prazo de entrega;
  - agendamento online;
  - resultados de clientes.

### Nortiq CRM
- Sistema por assinatura **para lojas** (nunca cite um ramo; veja a regra do CRM no passo 2): orçamentos do pedido à instalação, clientes com manutenção e garantia (avisa e deixa a mensagem pronta para o WhatsApp), agenda da equipe no Google Agenda, estoque com a planilha que a loja já usa, faturamento, metas e relatórios.
- Abre no navegador e no celular, até sem internet. Cada loja vê só os próprios dados.
- **Como vende:** a pessoa chama no WhatsApp e o Paulo mostra o sistema funcionando. O site é nortiqtec.com.br.
- O preço não vai no vídeo.
- **Não prometa:** aumento de vendas, resultados de clientes, integração com outros sistemas nem funções que o site não lista.

## Perfis já usados

| Semana | Perfil | Vídeo | Views | Vezes a média |
|---|---|---|---|---|
| teste 04/12/2026 | @oto.alvarenga | https://www.tiktok.com/@oto.alvarenga/video/7691278073597054209 | 41,3 mil | 139× |
| teste 04/12/2026 | @eupauloleme | https://www.instagram.com/reel/Df4q_aXvti1/ | 32,5 mil | 12,5× |
| (só na busca) | @brunoluissmkt | https://www.instagram.com/reel/DgY3kw6xblD | 193,5 mil | 93× |
| busca do CRM 04/12/2026 | @polvoapp.com.br | https://www.instagram.com/reel/DfiKrqajx99 | 199 mil | 92× |
| busca do CRM 04/12/2026 | @nuncacai | https://www.instagram.com/reel/DfpH5cksvz0 | 254 mil | 44× |
| 07/12/2026 (roteiro 4) | @ideivan_lima | https://www.instagram.com/reel/DfnQMnaJNxg | 82,1 mil | 32× |
| 07/12/2026 (roteiro 5) | @irmaosfiorio | https://www.instagram.com/reel/DeDHjgOP4rg | 3,6 milhões | 2.792× |

## Perfis de referência: quem atende donos de negócio

É o nosso caso: serviços para pequenos negócios. Aqui interessa **como eles conseguem clientes** pelo Instagram.

| Perfil | Vídeo | Views | Como capta cliente |
|---|---|---|---|
| @brunoluissmkt (319 mil seguidores) | https://www.instagram.com/reel/DgY3kw6xblD | 193,5 mil (93×) | Ensina uma estratégia para lotar a agenda de um studio e fecha com "Comente AGENDA que te mando o link": quem comenta vira conversa no direct |
| @eupauloleme (31,6 mil) | https://www.instagram.com/reel/Df4q_aXvti1 | 32,5 mil (12,5×) | Mostra o erro da profissional ("só divulga no status") e as peças que resolvem, uma por uma |
| @povsneves (55,6 mil) | https://www.instagram.com/reel/DdHGjDRRyRx | 1,2 milhão (29×) | Visita um pequeno negócio, conversa com o dono e conta a história dele |
| @guedesmktoficial (2,5 mil) | https://www.instagram.com/reel/Dfdv1kdg3Em | 28,9 mil (115×) | Conta pequena de marketing; viralizou com uma história pessoal, falando para a câmera, sobre o negócio de unhas da esposa |
| @revistapegn | https://www.instagram.com/reel/DeUkip3zZcz | 1,4 milhão (172×) | O dono conta "antes era tudo manual" e mostra a solução |
| @asofiaprado (TikTok) | https://www.tiktok.com/@asofiaprado/video/7692919972128967944 | 200 mil (180×) | Tela dividida comentando por que um negócio não atrai cliente |

Agências de sites e marketing achadas numa busca no Google, sem números de views: @imperasites, @origemsite, @clicksitego, @c2ti.sites, @planoadigital.marketing, @agenciabckdigital. A bio diz o serviço numa linha, chama para "faça seu orçamento" e tem o link do WhatsApp. Uma oferece 12 meses de hospedagem grátis, parecido com o nosso primeiro ano.

Na rotina de segunda, quando sobrar crédito, veja o melhor vídeo novo de um desses perfis (`creatorHandles`) e traga a ideia que servir para a Nortiq. Ao usar um depoimento de cliente, só com a autorização dele e sem números de resultado.

## Arquivado: quem vende sites com IA

Guardado para um projeto pessoal do Paulo, mais para frente, na conta pessoal dele. **A rotina da Nortiq não usa estes perfis.**

Esses perfis falam com quem quer renda extra e muitos vendem curso ou ferramenta (#higgsfieldpartner, #buildwithfloot são parcerias pagas). O nosso público é o dono do negócio. Copie o **formato** e a **tática**, nunca a promessa de dinheiro ("1k por dia", "20k até o Natal").

| Perfil | Vídeo | Views | O que aproveitar |
|---|---|---|---|
| (enviado pelo Paulo) | https://www.instagram.com/reel/Daxkgq-PSHh/ | — | Passo a passo sem fala, só texto na tela; mostra a prévia mandada à cliente e o Pix |
| @leo.3dlab | https://www.instagram.com/reel/DfikmweCqKL | 52,9 mil (31×) | "A IA acha o cliente, gera a abordagem e cria o site" — é o nosso fluxo: Prospecção, mensagem pronta e prévia |
| @mayacartertech | https://www.instagram.com/reel/DfqrOOtpVG- | 314 mil (27×) | Esquete: o prestador e um cliente desconfiado; depois a tela resolvendo o problema |
| @soraya_tech | https://www.instagram.com/reel/Df5_8CvxnGG | 900 mil | Gravação da tela com o rosto numa bolinha no canto (PIP), gancho com data: "até o Natal" |
| @ana_calazans.tech | https://www.instagram.com/reel/Df-DitUg7Vh | 52,4 mil (15×) | Rosto e tela divididos; mostra o site pronto no fim |
| @joaotalksai | https://www.instagram.com/reel/DfnnHWJRubb | 420 mil (124×) | Historinha animada do problema à solução (dá muito trabalho; só como ideia) |
