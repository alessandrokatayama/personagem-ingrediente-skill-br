# Questionários e templates copiáveis — Método Personagem-Ingrediente
<!--muse-->
Uso: responder o questionário → substituir as [VARIÁVEIS] → gerar no Muse.
Todas as imagens e todos os vídeos são criados exclusivamente pelo Muse.
<!--/muse-->
<!--prompts-->
Uso: escolher o gerador → responder o questionário → substituir as [VARIÁVEIS]
→ o usuário cola o prompt no gerador escolhido e devolve o resultado.
A skill só escreve os prompts; nunca gera imagem ou vídeo.
<!--/prompts-->
Prompts em inglês; questionários em português.

## A. Questionário rápido (5 minutos, antes de qualquer geração)
<!--prompts-->
0. **Gerador de imagem:** Flow / Kling / Muse / outro: ___
   **Gerador de vídeo:** Flow / Kling / Muse / outro: ___
<!--/prompts-->
1. **Prato:** ___  **País/região:** ___
2. **Elenco (3–5 ingredientes, esquerda→direita):** 1.___ 2.___ 3.___ 4.___ 5.___
   **Personalidade de cada um (1 palavra):** ___
3. **Vítima (quem recebe tudo):** ___  **Detalhe final/punchline (último a cair):** ___
   **Sai de qual personagem:** ___
4. **Cenário (estilo de cozinha):** ___  **Bancada (mármore/madeira/outro):** ___
   **Luz:** ___  **Paleta de cores:** ___  **Utensílios:** ___
   **Recipiente (prato/tigela/panela/copo):** ___
5. **Nível de nojo:** leve / médio / pesado  **Ação de cada personagem:** ___
   **Final do vídeo:** autor do punchline orgulhoso e os outros horrorizados /
   todos riem juntos / todos bravos e depois riem
6. **Idioma da legenda do post:** português / inglês / outro: ___
   **Áudio:** só sons, sem palavras (recomendado) / com fala no idioma: ___
   **Duração:** 10s em 1 take / 20s em 2 takes (padrão) / 30s em 3 takes
   **Formato:** vertical 9:16 (padrão) / 1:1 / 16:9

### Níveis de nojo
- **Leve:** espirro, arroto, suor e gotas derretidas.
- **Médio:** o leve + vomitar, cuspir e espremer.
- **Pesado:** o médio + saída pelas costas e jato de farelo sobre os outros. Tem
  mais chance de ser recusado pelo {{muse:Muse||prompts:gerador}}.
Derreter e esfarelar podem entrar em qualquer nível, se o usuário aprovar.
Em todos os níveis o nojo é cartunesco, nunca gráfico.

<!--prompts-->
### Pergunta 0 — leia assim para o usuário, antes de tudo
0) Em qual modelo vamos gerar as imagens e os vídeos: Flow, Kling, o próprio
Muse ou outro? Pode ser um para as imagens e outro para os vídeos. Eu escrevo
os prompts prontos para copiar, você gera lá e me manda o resultado para eu
conferir. Se for outro modelo, me conta: quantos segundos cada vídeo pode ter,
em que resolução sai, se aceita imagem inicial (e final) e se tem campo de
prompt negativo.

<!--/prompts-->
<!--muse-->
### Bloqueio de vídeo do Muse — pergunte assim
Mensagem exata do bloqueio:
`Your video limit for the last 7 days has been reached. Please try again later.`
("Seu limite de vídeos dos últimos 7 dias foi atingido. Tente novamente mais
tarde.") Se o texto mudar, reconheça pelo sentido: prazo de espera, limite de
vídeos ou data para tentar de novo. Pare e pergunte exatamente:
Já que o Muse está bloqueando a criação de vídeos, em qual app deseja criar? Eu gero o prompt correto.
Opções: Flow, Kling ou outro app. Depois da resposta, use o template C2.

<!--/muse-->
### Pergunta 3 explicada — leia assim para o usuário (sem jargão)
3) Quem vai sofrer a nojeira — e qual é o detalhe final engraçado?
Nos vídeos do método, os personagens montam o prato expelindo os próprios
ingredientes uns sobre os outros. Dois papéis fazem a piada funcionar:
• A VÍTIMA é o personagem que fica no meio e recebe tudo em cima dele — é a
  cara de nojo dele que faz o público rir. Normalmente é o ingrediente
  principal do prato (ex.: a salsicha no hot dog, a carne no hambúrguer).
• O DETALHE FINAL (o "punchline") é o último ingrediente que cai por cima de
  tudo, no fim do vídeo, saindo do personagem mais improvável — é a surpresa
  que fecha a piada (ex.: a batata palha saindo do pão no hot dog; as
  sementes de gergelim saindo do pão no hambúrguer).
Então me diz: quem é a vítima do seu prato? E qual detalhe final cai por
último, saindo de qual personagem? Se não souber, escreve "você escolhe" que
eu proponho a combinação mais engraçada para o seu prato e você só aprova.

### Pergunta 6 explicada — leia assim para o usuário
6) A legenda do post vai em português ou em outro idioma? É a legenda
escrita do post (título, texto e hashtags), não texto dentro do vídeo — o
vídeo não tem texto na tela. Opções: português (público do Brasil), inglês
(recomendado para alcance mundial no TikTok/Reels/Shorts) ou outro idioma —
me diz qual. E o áudio: os personagens vão falar ou fazer só sons? Só sons
(grunhidos, espirros, arrotos e efeitos de desenho, sem nenhuma palavra) é o
recomendado, porque funciona em qualquer país. Se quiser fala, me diz em
qual idioma — cada fala entra escrita no storyboard para você aprovar antes
de gerar, nenhuma fala é inventada na geração. Se não tiver preferência,
escreve "você escolhe". E o tamanho
do vídeo: 10s em 1 take (até 3 personagens), 20s em 2 takes (até 4, padrão
recomendado) ou 30s em 3 takes (até 5)? O formato recomendado é o vertical
9:16, entregue em 1080x1920{{muse:||prompts: quando o gerador permitir}}.

## B. Template — imagem inicial (grupo, start frame do vídeo)
Apague os números que sobrarem: com 3 personagens, tire o 4 e o 5.
Formato de entrega de toda imagem gerada: **JPEG de alta qualidade (.jpg)**
(trava 35). Se {{muse:o Muse||prompts:o gerador}} devolver WebP, PNG ou outro formato, converter para
JPEG antes de apresentar, salvar no pacote do elenco ou usar como referência.
```
Vertical 9:16 image, photorealistic 3D stylized animated film still, cute
anthropomorphic food characters with big bulging white eyes, tiny mouths, thin
little arms and legs, standing in a row behind a large empty [RECIPIENTE] on a
[BANCADA] countertop. Bright [ESTILO/PAÍS] kitchen background softly blurred
with [PALETA] accents, [LUZ], shallow depth of
field, commercial food photography lighting, 40mm lens look. Exactly [N]
characters, left to right: 1) [PERSONAGEM 1: formato, cor, textura, expressão];
2) [PERSONAGEM 2]; 3) [PERSONAGEM 3]; 4) [PERSONAGEM 4];
5) [PERSONAGEM 5]. All looking toward the
empty [RECIPIENTE], centered composition, [RECIPIENTE] in the lower
foreground, placed low so it never covers any character's feet, characters
large and prominent at the standard size: cast together about 85 to 90
percent of the frame width, tallest character about one third of the frame
height, heads around the upper middle of the frame, feet around 65 to 70
percent of the frame height, only a small clear margin on each side, never
small or distant characters, every character fully visible head to feet with
margin on all four sides, no body part cropped
by any edge, feet planted on the countertop with a contact shadow, whole cast in
sharp focus, no reflection of characters, no food in the [RECIPIENTE] yet, no text, no captions, no watermark, no logo, no brand names, no humans,
no human hands, no extra characters, no ingredient inside another character.
Nothing else is in the scene.
```

## B2. Template — quadro de ação (primeiro quadro do take 1)
Gere depois de aprovar a imagem inicial, anexando ela. É a mesma cena, com a
primeira ação do storyboard já no meio. Sem este quadro o vídeo abre parado, e
muita gente sai antes da primeira piada. Entram só a ação e o que cai dela, como
aprovados: nenhum personagem, objeto ou ingrediente a mais.
```
Edit the attached image. Keep everything exactly as it is: the same [N]
characters, same shapes, faces, colors, sizes and places, same kitchen, same
[BANCADA], same light and same camera. Change only this: [PERSONAGEM DA PRIMEIRA
AÇÃO] is at the [RECIPIENTE], caught in the middle of [PRIMEIRA AÇÃO APROVADA],
with [O QUE CAI] already falling and touching the inside of the [RECIPIENTE].
The others stay in place and only react with their faces: [REAÇÕES APROVADAS].
Every character fully visible head to feet. No text, no humans, no hands, no
extra characters, no new objects. Nothing else is in the scene.
```

## C. Template — vídeo, um take (~10s)
Gere um take por vez. O take 1 parte do quadro de ação aprovado (B2); cada take seguinte
continua o clipe aprovado {{muse:no Muse||prompts:no gerador escolhido}} a partir do último frame exato. Só o último
take do vídeo traz o punchline e o final escolhido: nos outros takes, apague o
trecho "LAST TAKE"; no último, apague só o rótulo. O trecho "TAKE 1" segue a mesma
regra: fica só no primeiro take, sem o rótulo.
No take 1, a primeira linha começa em 0 com a ação já acontecendo e com som.
Nunca escreva um trecho de espera, como "everyone waits".
O loop é o recomeço do vídeo no player: nunca peça o corte de volta no prompt.
Quando o take tiver derreter, esfarelar ou espremer, acrescente depois de "humor
for all ages.": `Only exception: [PERSONAGEM] transforms exactly as written below,
always inside the frame.`
```
Vertical 9:16 video, [DURAÇÃO DO TAKE] seconds, single continuous shot, continuing
exactly from the reference image: same characters, positions, expressions,
container contents, kitchen and camera. Static locked camera at counter
height, slight high angle, 40mm lens, f/2.8, no cuts, no zoom, no pan, no
camera movement. Photorealistic 3D stylized animated film look, cute anthropomorphic
food characters with big bulging eyes, tiny mouths, thin little arms and legs.
[ESTILO/PAÍS] kitchen with [PALETA] accents, [BANCADA] countertop, [LUZ],
shallow depth of field. In the foreground the [RECIPIENTE]. Left to right:
[DESCRIÇÕES LITERAIS DA BÍBLIA]. Keep every character exactly as in the
reference: same shapes, faces and colors. Every character stays fully in
frame for the whole take: nobody disappears, exits or is cropped, and no head,
arm, hand, leg or foot ever leaves the frame. Keep the characters at the
standard large size of the start frame for the whole take, cast together
about 85 to 90 percent of the frame width; the cast never shrinks or moves
away from the camera. Feet stay on the countertop, whole
cast in sharp focus, no reflection of characters. Strictly one character acts at a
time; the others stay in place and only do the reactions written below. Silly cartoon
humor for all ages.

TAKE 1: The action is already happening in the very first frame, and its sound is
heard from the first instant. Nobody waits.
[0–X s]: [QUEM AGE — ação da tabela E — o que cai no recipiente — reação dos outros]. SOUND: [EFEITOS].
[X–Y s]: [PRÓXIMA AÇÃO]. SOUND: [EFEITOS].
LAST TAKE: [Y–Z s]: [PUNCHLINE — o último detalhe sai do personagem errado
e atinge o prato e os outros]. [Z–fim, cerca de 1 s]: every character back in
its own place, holding [FINAL ESCOLHIDO NO QUESTIONÁRIO].

Audio (sounds only, the default): no dialogue, no narration, no music. Only
short cartoon non-verbal vocalizations of effort and shock synced to each
action and reaction, plus the cartoon sound effects written above.
Audio (only when the user chose speech in question 6): characters speak only
these exact approved lines, in [IDIOMA DA FALA], and nothing else: [FALAS
APROVADAS NO STORYBOARD]. No narration, no music, no other words.

No on-screen text, no captions, no watermark, no logo, no brand names.
```

## C2. Template — vídeo simples para outro app
Use para Flow, Kling ou outro app{{muse:, quando o Muse bloquear a geração de vídeos||prompts: que não seja o Muse}}.
É um roteiro curto: só entra o que foi aprovado no storyboard. Antes de entregar,
confira cada objeto do prompt contra a ficha do elenco e apague o que não foi
aprovado. Se o app tiver campo de prompt negativo, mova a última linha para lá,
só com os termos.
```
Animate the attached image. Keep it exactly as it is: the same [N] characters in
the same places, the same [RECIPIENTE], the same [BANCADA] countertop and the
same [ESTILO/PAÍS] kitchen. Vertical 9:16, [DURAÇÃO DO TAKE] seconds, static
camera, no cuts, no zoom, no camera movement. 3D animated cartoon style.

[0–X s]: [PERSONAGEM] [AÇÃO APROVADA], already happening in the first frame (só no take 1). The others only react with their faces.
[X–Y s]: [PERSONAGEM] [AÇÃO APROVADA]. The others only react with their faces.
[Y–fim]: [FINAL APROVADO, só no último take].

Only these appear: [PERSONAGENS], [RECIPIENTE], [O QUE CAI NO RECIPIENTE],
[BANCADA] and the kitchen of the image. Nothing else is in the scene.
Sound: [EFEITOS APROVADOS]. No music, no voices, no on-screen text.
No humans, no hands, no new objects, no extra characters, no watermark.
```
Anexe sempre a imagem certa: no take 1, o quadro de ação aprovado (B2); nos seguintes, o
último frame aprovado do take anterior.

<!--muse-->
## D. Linha de exclusões (dentro do próprio prompt)
O Muse não documenta um campo separado de prompt negativo. Os templates B e C já
<!--/muse-->
<!--prompts-->
## D. Linha de exclusões
Se o gerador escolhido tiver campo de prompt negativo, cole lá só os termos, sem
o "no" (humans, text, watermark...). Se não tiver, os templates B e C já
<!--/prompts-->
trazem as exclusões. Em prompts de correção, cole esta linha no final:
```
No humans, no human hands, no text, no captions, no watermark, no logo, no brand
names, no extra or duplicate characters, no ingredient inside another character,
no cropped or missing body parts, no character leaving the scene, no reflection
of characters, no floating or blurred characters, no realistic gore.
```
Para vídeo, acrescente: `No camera movement, no cuts, no zoom, no pan, no music.`

## E. Frases de ação prontas (colar na sequência)
- Vomitar: `leans over the [RECIPIENTE] and throws up a thick stream of [INGREDIENTE] ONLY out of its mouth into it`
- Expelir (personagem baixo ou largo): `stays in its own place and turns a full 180 degrees so its face is hidden and its backside points directly at the camera and down toward the [RECIPIENTE] in the foreground, bends forward away from the camera, and [INGREDIENTE] comes out ONLY downward from the small hole centered on its backside, straight into the [RECIPIENTE]; no profile or side view, no hole on its side, flank or belly, no [INGREDIENTE] coming out of its side or mouth; then it turns back to its place and faces the camera again`
- Cuspir (personagem comprido e em pé, como linguiça, salsicha, banana, cenoura): `coughs and spits [INGREDIENTE] ONLY out of its mouth, one piece at a time, into the [RECIPIENTE]`
- Peidar grão (personagem baixo ou largo): `stays in its own place and turns a full 180 degrees so its face is hidden and its backside points directly at the camera and down toward the [RECIPIENTE], bends forward away from the camera almost horizontal, and sprays a jet of [GRÃO/FARELO] ONLY from the small hole centered on its backside, in an arc over the other characters, raining down on the dish; no profile or side view, no hole or jet from its side; then it turns back to its place and faces the camera again`
- Arrotar: `burps a cloud of [VAPOR/PÓ] over the dish, eyes watering`
- Espirrar: `sneezes a cloud of [PÓ] over everything; the others sneeze too`
- Suar/chorar: `sweats drops of [ÓLEO/CALDA] that drip onto the dish`
- Derreter: `starts melting, body softening and dripping over the dish, panicking`
- Esfarelar: `throws itself face-first into the [RECIPIENTE] and crumbles into pieces`
- Espremer: `squeezes itself into the [BASE], eyes bulging, body squished tight` ([BASE] é a comida já montada no recipiente, nunca outro personagem)
- Reação padrão: `the others gasp with shocked "O" mouths` / `looks disgusted, hand on its head`

## F. Exemplo preenchido — hot dog com batata palha
Questionário: prato hot dog (BR), cozinha creme com vermelho/mostarda, elenco
pão preocupado / salsicha musculosa / ketchup / mostarda, vítima = salsicha,
punchline = batata palha peidada pelo pão, nojo médio-pesado, prato branco,
legenda em inglês: "So THAT'S how the crunchy potato sticks get on top. 🤣"
Estudo de caso nº 1 do método: punchline por último, vítima no meio do
elenco, legenda entregando a piada.
