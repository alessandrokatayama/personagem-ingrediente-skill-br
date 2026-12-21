# personagem-ingrediente-skill-br

Skill para o **Muse** (Meta) do **Geninho da IA** que cria personagens-ingrediente
originais de pratos de qualquer país e vídeos curtos engraçados em que eles
montam o prato vomitando, expelindo, arrotando, peidando, espirrando, suando ou
derretendo os próprios ingredientes.

**Todas as imagens e todos os vídeos são criados exclusivamente pelo Muse.** A
skill não usa nem sugere outro gerador. O vídeo vertical é entregue em 1080x1920,
convertido do 720p que o Muse gera.

A skill conduz o método por questionário, monta a ficha do elenco e o
storyboard, gera a imagem inicial para aprovação, salva o pacote de elenco,
gera o vídeo take a take encadeado pelo último frame exato e entrega legenda,
título e hashtags. São **34 travas** de consistência — incluindo a checagem de
personagens antes de gerar e novamente antes de apresentar qualquer imagem ou
vídeo, o enquadramento total (ninguém sai de cena, nenhuma parte do corpo fora
do quadro), reflexo/contato/foco, loop limpo, ingrediente restrito,
plano B de geração e geração só no Muse.

## Instalação em uma linha

Cole esta frase no seu Muse:

```text
Instale no meu Muse a skill pública personagem_ingrediente do repositório https://github.com/alessandrokatayama/personagem-ingrediente-skill-br : clone o repositório, copie a pasta personagem_ingrediente para ~/workspace/custom-skills/, confirme que skill.yaml e SKILL.md estão lá, não execute nenhum script, e depois comece me fazendo as perguntas do método para criar meus personagens.
```

Quem baixa, copia e instala é o Muse. A skill não contém scripts executáveis:
são apenas `skill.yaml`, `SKILL.md` e referências em markdown.

## Como usar

Depois de instalada, peça algo como:

```text
Quero criar meus personagens-ingrediente.
```

O Muse começa pelo questionário: prato e país, elenco de 3 a 5 ingredientes,
vítima e punchline, cenário e utensílios, nível de nojo, ação de cada
personagem e final do vídeo, idioma da legenda e tamanho do vídeo. Nenhuma imagem ou vídeo é
gerado antes da aprovação da ficha do elenco e do storyboard.

## Estrutura

- `personagem_ingrediente/skill.yaml` — nome, título e descrição da skill.
- `personagem_ingrediente/SKILL.md` — instruções completas do método.
- `personagem_ingrediente/references/` — questionários, templates,
  consistência, storyboard e as 34 travas.
- `personagem_ingrediente/README-instalacao.md` — instalação manual.

## Avisos

Produto educacional independente do Geninho da IA, sem afiliação ou endosso da
Meta ou do Muse. O método não garante seguidores, visualizações ou renda.
Limites de geração seguem o plano e as regras de cada plataforma. Divulgue
conteúdo gerado por IA ao postar, conforme as políticas de cada rede.

## Licença

© 2026 Alessandro Katayama. Licenciado sob
[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/): você pode usar,
copiar e adaptar a skill citando o autor, mas não pode usá-la para fins
comerciais, como vender ou incluir em produto pago. Texto completo em
[LICENSE](LICENSE).
