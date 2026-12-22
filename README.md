# personagem-ingrediente-skill-br

Skill do **Geninho da IA** para **Muse, Claude e ChatGPT** que cria personagens-ingrediente
originais de pratos de qualquer país e vídeos curtos engraçados em que eles
montam o prato vomitando, expelindo, arrotando, peidando, espirrando, suando ou
derretendo os próprios ingredientes.

## Qual versão usar?

| Onde você usa | Versão | O que ela faz |
|---|---|---|
| Muse | `personagem_ingrediente/` | Gera as imagens e os vídeos dentro do próprio Muse |
| Claude | `pacotes/personagem-ingrediente-claude-chatgpt.zip` | Escreve os prompts; você gera no modelo que escolher |
| ChatGPT | o mesmo ZIP do Claude | Escreve os prompts; você gera no modelo que escolher |

**No Muse**, todas as imagens e todos os vídeos são criados exclusivamente pelo
Muse. O vídeo vertical é entregue em 1080x1920, convertido do 720p que o Muse gera.

**No Claude e no ChatGPT**, a skill não gera imagem nem vídeo. A primeira
pergunta é em qual modelo vamos gerar as imagens e os vídeos: Flow, Kling, o
próprio Muse ou outro. Ela escreve cada prompt pronto para copiar, ajustado aos
limites desse modelo, e confere a imagem ou o vídeo que você devolver.

A skill conduz o método por questionário, monta a ficha do elenco e o
storyboard, gera a imagem inicial para aprovação, salva o pacote de elenco,
gera o vídeo take a take encadeado pelo último frame exato e entrega legenda,
título e hashtags. São **35 travas** de consistência — incluindo a checagem de
personagens antes de gerar e novamente antes de apresentar qualquer imagem ou
vídeo, o enquadramento total (ninguém sai de cena, nenhuma parte do corpo fora
do quadro), reflexo/contato/foco, loop limpo, ingrediente restrito,
plano B de geração, geração só no Muse, tamanho padrão grande dos
personagens (elenco ocupando 85% a 90% da largura do quadro) e imagem
sempre entregue em JPEG.

## Instalação no Muse

Cole esta frase no seu Muse:

```text
Instale no meu Muse a skill pública personagem_ingrediente do repositório https://github.com/alessandrokatayama/personagem-ingrediente-skill-br : clone o repositório em uma pasta temporária e copie a pasta personagem_ingrediente inteira para ~/workspace/custom-skills/personagem_ingrediente/. Se já houver uma versão antiga nesse lugar, substitua só os arquivos da skill e não mexa nos meus pacotes de elenco. Confirme que skill.yaml, SKILL.md e os dois arquivos da pasta references estão lá e me diga a versão instalada. Não execute nenhum script. Depois leia o SKILL.md e as duas referências e comece me fazendo as perguntas do método para criar meus personagens.
```

Quem baixa, copia e instala é o Muse. A skill não contém scripts executáveis:
são apenas `skill.yaml`, `SKILL.md` e referências em markdown.

**Para conferir:** abra uma conversa nova e pergunte "Você tem a skill
personagem_ingrediente? Qual é a versão?". Se o Muse não encontrar, peça para ele
verificar se o `SKILL.md` está em
`~/workspace/custom-skills/personagem_ingrediente/SKILL.md`, sem uma pasta a mais no
caminho.

**Para atualizar:** cole a mesma frase de novo e abra uma conversa nova.

## Instalação no Claude

1. Baixe o arquivo
   [`personagem-ingrediente-claude-chatgpt.zip`](pacotes/personagem-ingrediente-claude-chatgpt.zip).
   Não descompacte.
2. No Claude, envie o ZIP na área de Skills das configurações e ative a skill.
   É preciso ter a execução de código ligada.
3. Abra uma conversa nova e peça: "Quero criar meus personagens-ingrediente."

## Instalação no ChatGPT

Envie o mesmo ZIP na área de Skills do ChatGPT e ative a skill. Em dezembro de
2026, as Skills nativas estavam em beta nos planos de empresa (workspace), e
usuários dos planos Plus e Pro relatavam não ter o recurso. Se o seu plano não
mostrar Skills, ainda não há uma forma oficial de instalar.

## Como usar

Depois de instalada, peça algo como:

```text
Quero criar meus personagens-ingrediente.
```

A skill começa pelo questionário (no Claude e no ChatGPT, depois de perguntar o modelo gerador): prato e país, elenco de 3 a 5 ingredientes,
vítima e punchline, cenário e utensílios, nível de nojo, ação de cada
personagem e final do vídeo, idioma da legenda, fala ou só sons e tamanho do vídeo. Nenhuma imagem ou vídeo é
gerado antes da aprovação da ficha do elenco e do storyboard.

## Estrutura

- `personagem_ingrediente/` — versão do Muse (`skill.yaml`, `SKILL.md`,
  referências e instalação manual).
- `pacotes/claude-chatgpt/personagem-ingrediente/` — versão do Claude e do
  ChatGPT, com o perfil de cada gerador em `references/geradores.md`.
- `pacotes/personagem-ingrediente-claude-chatgpt.zip` — a mesma versão, pronta
  para enviar.
- `fonte/` — a fonte única das duas versões.
- `ferramentas/gerar_pacotes.py` — gera as duas versões a partir da fonte.

### Para quem edita a skill

Edite **só a pasta `fonte/`** e depois rode:

```bash
python3 ferramentas/gerar_pacotes.py
python3 ferramentas/gerar_pacotes.py --check
```

As pastas das versões e o ZIP são gerados pelo script. Não edite essas pastas à
mão, senão a próxima geração apaga a mudança. A explicação das marcações está no
começo do script.

## Avisos

Produto educacional independente do Geninho da IA, sem afiliação ou endosso da
Meta, do Muse, da Anthropic, da OpenAI, do Google ou da Kling. O método não garante seguidores, visualizações ou renda.
Limites de geração seguem o plano e as regras de cada plataforma. Divulgue
conteúdo gerado por IA ao postar, conforme as políticas de cada rede.

## Licença

© 2026 Alessandro Katayama. Licenciado sob
[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/): você pode usar,
copiar e adaptar a skill citando o autor, mas não pode usá-la para fins
comerciais, como vender ou incluir em produto pago. Texto completo em
[LICENSE](LICENSE).
