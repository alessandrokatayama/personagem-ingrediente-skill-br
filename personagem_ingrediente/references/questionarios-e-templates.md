# Questionários e templates copiáveis — Método Personagem-Ingrediente v1
Uso: responder o questionário → substituir as [VARIÁVEIS] → colar no gerador.
Prompts em inglês (geradores respondem melhor); questionários em português.

## A. Questionário rápido (5 minutos, antes de qualquer geração)
**Prato:** ___  **País/região:** ___  **Cenário (estilo de cozinha):** ___
**Elenco (3–5 ingredientes, esquerda→direita):** 1.___ 2.___ 3.___ 4.___ 5.___
**Personalidade de cada um (1 palavra):** ___
**Vítima:** ___  **Punchline (último detalhe):** ___
**Nível de nojo:** leve / médio / pesado
**Recipiente (prato/tigela/panela/copo):** ___
**Bancada (mármore/madeira/outro):** ___  **Luz:** ___
**Final do vídeo:** autor do punchline orgulhoso e os outros horrorizados / todos riem juntos / todos bravos e depois riem
**Idioma da legenda:** ___  **Duração:** 10s em 1 take / 20s em 2 takes (padrão) / 30s em 3 takes

## B. Template — imagem inicial (grupo, start frame do vídeo)
```
Vertical 9:16 image, photorealistic 3D Pixar-style animation still, cute
anthropomorphic food characters with big bulging white eyes, tiny mouths, thin
little arms and legs, standing in a row behind a large empty [RECIPIENTE] on a
[BANCADA] countertop. Bright [ESTILO/PAÍS] kitchen background softly blurred
with [PALETA] accents, [LUZ], shallow depth of
field, commercial food photography lighting, 40mm lens look. Exactly [N]
characters, left to right: 1) [PERSONAGEM 1: formato, cor, textura, expressão];
2) [PERSONAGEM 2]; 3) [PERSONAGEM 3]; 4) [PERSONAGEM 4]. All looking toward the
empty [RECIPIENTE], centered composition, [RECIPIENTE] large in the lower
foreground, every character fully visible head to feet with margin on all
four sides, no body part cropped by any edge, no food in the [RECIPIENTE]
yet, no text, no captions, no watermark, no logo, no brand names, no humans,
no hands, no extra characters, no ingredient inside another character.
```

## C. Template — vídeo, um take (~10s)
Gere um take por vez. O take 1 parte do start frame aprovado; cada take seguinte
parte do último frame exato do take anterior. Só o último take do vídeo traz o
punchline e o final escolhido.
```
Vertical 9:16 video, [DURAÇÃO DO TAKE] seconds, single continuous shot, continuing
exactly from the reference image: same characters, positions, expressions,
container contents, kitchen and camera. Static locked camera at counter
height, slight high angle, 40mm lens, f/2.8, no cuts, no zoom, no pan, no
camera movement. Photorealistic 3D Pixar-style animation, cute anthropomorphic
food characters with big bulging eyes, tiny mouths, thin little arms and legs.
[ESTILO/PAÍS] kitchen with [PALETA] accents, [BANCADA] countertop, [LUZ],
shallow depth of field. In the foreground the [RECIPIENTE]. Left to right:
[DESCRIÇÕES LITERAIS DA BÍBLIA]. Keep every character exactly as in the
reference: same shapes, faces and colors. Every character stays fully in
frame for the whole take: nobody disappears, exits or is cropped, and no head,
arm, hand, leg or foot ever leaves the frame. Strictly one character acts at a
time; the others stand still and only react with their faces. Silly cartoon
humor for all ages.

[0–X s]: [QUEM AGE — ação da tabela E — o que cai no recipiente — reação dos outros]. SOUND: [EFEITOS].
[X–Y s]: [PRÓXIMA AÇÃO]. SOUND: [EFEITOS].
Last take only — [Y–Z s]: [PUNCHLINE — o último detalhe sai do personagem errado
e atinge o prato e os outros]. [Z–fim]: [FINAL ESCOLHIDO NO QUESTIONÁRIO].

Audio: no dialogue, no narration, no music. Only short cartoon non-verbal
vocalizations of effort and shock synced to each action and reaction, plus the
cartoon sound effects written above.

No on-screen text, no captions, no watermark, no logo, no brand names.
```

## D. Negative prompt padrão
```
no humans, no hands, no text, no captions, no watermark, no logo, no brand
names, no camera movement, no cuts, no zoom, no pan, no dark lighting, no extra
characters, no duplicate characters, no ingredient inside another character,
no character out of frame, no cropped body, no cut-off head, arms, hands,
legs or feet, no character disappearing or exiting the scene, no realistic gore
```

## E. Frases de ação prontas (colar na sequência)
- Vomitar: `leans over the [RECIPIENTE] and throws up a thick stream of [INGREDIENTE] ONLY out of its mouth into it`
- Expelir (personagem baixo ou largo): `turns its back to the [RECIPIENTE], facing the camera, and [INGREDIENTE] comes out ONLY from a small hole on its backside into the [RECIPIENTE]`
- Cuspir (personagem comprido e em pé, como linguiça, salsicha, banana, cenoura): `coughs and spits [INGREDIENTE] ONLY out of its mouth, one piece at a time, into the [RECIPIENTE]`
- Peidar grão: `turns its back, bends over almost horizontal, and sprays a jet of [GRÃO/FARELO] in an arc over the other characters, raining down on the dish`
- Arrotar: `burps a cloud of [VAPOR/PÓ] over the dish, eyes watering`
- Espirrar: `sneezes a cloud of [PÓ] over everything; the others sneeze too`
- Suar/chorar: `sweats drops of [ÓLEO/CALDA] that drip onto the dish`
- Derreter: `starts melting, body softening and dripping over the dish, panicking`
- Esfarelar: `throws itself face-first into the [RECIPIENTE] and crumbles into pieces`
- Espremer: `squeezes itself into the [BASE], eyes bulging, body squished tight`
- Reação padrão: `the others gasp with shocked "O" mouths` / `looks disgusted, hand on its head`

## F. Exemplo preenchido — hot dog com batata palha
Questionário: prato hot dog (BR), cozinha creme com vermelho/mostarda, elenco
pão preocupado / salsicha musculosa / ketchup / mostarda, vítima = salsicha,
punchline = batata palha peidada pelo pão, nojo médio-pesado, prato branco,
legenda em inglês: "So THAT'S how the crunchy potato sticks get on top. 🤣"
