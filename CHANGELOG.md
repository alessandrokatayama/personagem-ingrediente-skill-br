# Changelog

## 1.4.0 — 2026-12-24

O vídeo passa a começar com a ação acontecendo. No primeiro vídeo publicado com a
retenção medida, a primeira ação só começava em 1,6 s, e cerca de 37% de quem
abriu saiu até os 2 segundos. Quem passou da abertura ficou.

- Trava 26: a primeira ação já está em andamento no quadro 1, com som. Antes
  bastava ser legível nos 2 primeiros segundos. A reação final dura cerca de 1
  segundo e o vídeo acaba ali, porque houve outra queda no fim.
- Novo template B2, o quadro de ação: uma edição da imagem inicial aprovada, com
  a primeira ação no meio. O take 1 parte dele. Custa uma imagem a mais.
- Templates C e C2 e storyboard: o take 1 nunca tem trecho de espera.
- Continua proibido acrescentar personagem, objeto ou ingrediente à cena.

É um vídeo só, com 225 views: a mudança ainda precisa ser confirmada nos próximos.

## 1.3.0 — 2026-12-23

- Muse: quando o Muse bloquear a geração de vídeos (prazo de espera, como 7
  dias, limite de vídeos ou data para tentar de novo), a skill para e pergunta:
  "Já que o Muse está bloqueando a criação de vídeos, em qual app deseja criar?
  Eu gero o prompt correto." Depois escreve os prompts dos vídeos para o app
  escolhido (Flow, Kling ou outro). As imagens continuam vindo do Muse.
  O sinal principal é a mensagem exata do Muse: "Your video limit for the last
  7 days has been reached. Please try again later."; se o texto mudar, a skill
  reconhece o bloqueio pelo sentido.
- Nova seção "Keep every prompt literal" nas duas versões: roteiro simples e
  direto, só com elementos aprovados, checagem de cada objeto do prompt e
  "Nothing else is in the scene." no fim da cena.
- Novo template C2, de vídeo simples para outro app.
- `geradores.md` passa a fazer parte também da versão do Muse.

## 1.2.0 — 2026-12-22

- Nova versão para Claude e ChatGPT, só de prompts: a skill nunca gera imagem
  ou vídeo. A primeira pergunta é em qual modelo o usuário vai gerar as imagens
  e os vídeos (Flow, Kling, o próprio Muse ou outro), e os prompts seguem os
  limites desse modelo. O usuário devolve cada resultado para conferência.
- Novo `references/geradores.md` com os limites de Flow, Kling e Muse em
  dezembro de 2026 e as perguntas para outro modelo.
- Fonte única em `fonte/` e script `ferramentas/gerar_pacotes.py`, que gera a
  versão do Muse e a do Claude/ChatGPT, com o ZIP pronto para enviar.
- Versão do Muse sem mudança de método. Correção: o último frame extraído é
  salvo em `.jpg`, como manda a trava 35 (antes dizia `.png`).

## 1.1.5 — 2026-12-21

- Correção da ação pelas costas: o personagem fica no próprio lugar, vira
  180 graus inteiros (rosto escondido, bunda apontando direto para a câmera
  e para baixo, em direção ao recipiente), inclina para frente, para longe
  da câmera, e o ingrediente sai só para baixo, do furo pequeno
  centralizado na bunda, direto no recipiente. Sem vista de perfil, sem
  furo na lateral, flanco ou barriga e sem ingrediente saindo pelo lado ou
  pela boca — furo ou jato pela lateral do corpo reprova a geração.
  Frases de expelir e de peidar grão reescritas com essa orientação.

## 1.1.4 — 2026-12-21

- Tamanho padrão grande do personagem (trava 29): elenco junto ocupando
  cerca de 85% a 90% da largura do quadro, personagem mais alto com cerca
  de um terço da altura, margem pequena e visível dos lados. Personagem
  pequeno ou distante reprova e regenera; o enquadramento total manda no
  tamanho.
- Trava 35 — imagem sempre em JPEG: imagem inicial, referências, folha de
  expressões, último frame extraído e capa são salvos e entregues em JPEG
  de alta qualidade (.jpg); outro formato devolvido pelo Muse é convertido
  antes de apresentar, salvar ou usar como referência.
- Pergunta 6 também pergunta o áudio: só sons, sem palavras (recomendado),
  ou com fala — nesse caso, idioma perguntado e cada fala aprovada no
  storyboard antes de gerar. Trava 8 ajustada para os dois modos.

## 1.1.3 — 2026-12-21

- `SKILL.md` sem frontmatter: no Muse, nome e descrição ficam só no `skill.yaml`.
- Frase de instalação confere também a pasta `references`, informa a versão e
  substitui a versão antiga sem mexer nos pacotes de elenco.
- Instruções para conferir a instalação e para atualizar.

## 1.1.2 — 2026-12-21

- Trava 34 — geração só no Muse: toda imagem e todo vídeo são criados
  exclusivamente pelo Muse. Removida a seção que mandava procurar conectores.
- Recuperadas as correções da 1.0.2 perdidas na 1.1.0: referências ligadas,
  idioma do usuário, travas numeradas, regras de prompt, template por take,
  ação "Cuspir", bancada, luz e final no questionário, instalação e licença.
- Entrega final em 1080x1920, convertida do 720p (720x1280) que o Muse gera.
- Limites do Muse: takes de cerca de 10s e exclusões dentro do prompt, sem campo
  de prompt negativo.
- Contradições resolvidas: derreter, esfarelar e espremer continuam como
  transformações cômicas e deixam de ser reprovadas pelas travas;
  o loop sai do prompt; o recipiente não cobre os pés.
- Prompts sem citar estúdio de cinema; frase "Expelir" com a posição do
  personagem corrigida em relação à câmera.
- Questionário numerado de 1 a 6, com níveis de nojo definidos e elenco máximo
  por duração.
- `SKILL.md` com frontmatter (`name` e `description`).

## 1.1.1 — 2026-12-20

- Pergunta 3 do questionário reescrita em linguagem de leigo: explica quem é
  a vítima (quem fica no meio e recebe tudo) e o detalhe final/punchline (o
  último ingrediente a cair, saindo do personagem mais improvável), com
  exemplos (hot dog e hambúrguer) e a opção "você escolhe". Sem mudança nas
  33 travas nem no fluxo.
- Pergunta 6 do questionário detalhada: pergunta explicitamente se a legenda
  do post vai em português ou outro idioma (português, inglês recomendado
  para alcance mundial, ou outro), esclarecendo que é a legenda escrita do
  post, não texto dentro do vídeo, com a opção "você escolhe".

## 1.1.0 — 2026-12-20

- Travas 30–33: reflexo/contato/foco, loop limpo, ingrediente restrito e
  utensílio perigoso, estimativa e plano B de geração.
- Entrega com alt text, specs reais dos arquivos e aprendizado pós-post no
  histórico do pacote.
- Correções: exemplo sem caminho interno, template de imagem com 5º
  personagem, questionário com opção de 3 takes, README completo e versão
  no skill.yaml.

## 1.0.2 — 2026-12-20

- `SKILL.md` agora aponta para as duas referências, inclusive
  `consistencia-e-storyboard.md`, e manda falar no idioma do usuário.
- Travas do `SKILL.md` numeradas de 1 a 29, na mesma ordem da referência; a
  trava 27 (junção fluida) passou a constar da lista.
- Nova seção sobre filtro de conteúdo: saída pelas costas só com "small hole",
  nunca em personagem comprido e em pé, e nunca reenviar prompt recusado.
- Template de vídeo refeito para um take de ~10s encadeado pelo último frame,
  sem corte de loop dentro do take.
- Cenário sai do questionário (bancada e luz incluídas); mármore e luz de janela
  só como padrão quando o usuário pede para escolher.
- Questionário com 3 durações (10s, 20s, 30s) e escolha do final do vídeo.
- Frase de "Expelir" sem "cannon"; nova frase "Cuspir" para personagens
  compridos.
- Exemplo do hot dog sem caminhos de arquivos que não estão no repositório.
- `README-instalacao.md` sem o ZIP inexistente e com as duas referências.
- Licença CC BY-NC 4.0 (arquivo `LICENSE` e seção no README).

## 1.0.1 — 2026-12-20

- Trava 29 — enquadramento total: todos os ingredientes enquadrados e visíveis
  do primeiro ao último frame; nenhum personagem some ou sai de cena e nenhuma
  parte do corpo sai do enquadramento. Fora do quadro reprova a geração.

## 1.0.0 — 2026-12-20

- Primeira publicação pública da skill `personagem_ingrediente`.
- Método completo por questionário: ficha do elenco, storyboard, imagem
  inicial, pacote de elenco salvo, vídeo take a take pelo último frame exato,
  legenda, título e hashtags.
- 28 travas de consistência, incluindo junção fluida dos takes e checagem de
  personagens antes de gerar e antes de apresentar imagem ou vídeo.
