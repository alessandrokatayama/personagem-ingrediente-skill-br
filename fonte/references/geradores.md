# Perfis dos geradores — {{muse:quando o Muse bloquear os vídeos||prompts:modo só prompts}}

{{muse:Use este arquivo só quando o Muse bloquear a geração de vídeos. A skill escreve os prompts dos vídeos e o usuário gera no app que escolheu; as imagens continuam vindo do Muse.||prompts:A skill escreve os prompts e o usuário gera na ferramenta que escolheu.}} Os dados
abaixo foram conferidos em dezembro de 2026, nas páginas oficiais. Essas
ferramentas mudam com frequência: confirme sempre com o usuário o que aparece na
tela dele antes de planejar os takes.

## Como usar este arquivo
1. {{muse:Pergunte em qual app o usuário quer criar os vídeos (pergunta do bloqueio).||prompts:Pergunte o gerador de imagem e o de vídeo (pergunta 0 do questionário).}}
2. Leia o perfil escolhido e confirme com o usuário: duração por take,
   resolução, formato 9:16, imagem inicial, imagem final, continuar clipe,
   imagens de referência, campo de prompt negativo e som.
3. Escreva na ficha do elenco o gerador e os limites confirmados.
4. Planeje os takes dentro desses limites. O alvo continua sendo cerca de
   10 segundos por take.

## Flow (Google)
- **Imagem:** modelos Nano Banana (Nano Banana 3 aceita até 14 imagens de
  referência). Peça a imagem inicial em 9:16.
- **Vídeo, Omni Flash 1.2:** de 3 a 10 segundos sem assinatura e de 3 a 15
  segundos com assinatura paga. Gera em 720p (ou 360p, mais barato). Assinantes
  podem fazer upscale para 1080p. Tem "Frames to Video" (imagem inicial),
  ingredientes (referências) e, para assinantes, extensão do clipe.
- **Vídeo, Veo 3.1 Lite:** takes de 4, 6 ou 8 segundos, só 720p. Aceita imagem
  inicial, ou imagem inicial e final. Não estende clipe.
- **Encadear takes:** use o último frame aprovado como imagem inicial ("Frames
  to Video"), ou a extensão do clipe quando o usuário tiver.
- **Prompt negativo:** não documentado. Deixe as exclusões dentro do prompt.
- **1080x1920:** peça o upscale para 1080p quando o usuário tiver assinatura;
  senão, converta o final (seção "Entrega em 1080x1920").
- Fonte: https://support.google.com/flow/answer/16352836

## Kling (Kling 4.0)
- **Vídeo:** de 3 a 30 segundos, em passos de 1 segundo (padrão 10). Gera em
  720p, 1080p ou 4K. A versão Flash vai de 3 a 20 segundos e só em 720p.
  Formato 9:16 disponível.
- **Imagem inicial e final:** pelo recurso "Keyframes", com imagens. Keyframes
  e Omni Reference não podem ser usados na mesma geração: para encadear takes,
  use o último frame aprovado como keyframe inicial.
- **Referências:** Omni Reference aceita imagens marcadas como @Image1, @Image2
  etc. Use para manter o elenco quando não houver keyframe.
- **Som:** áudio estéreo gerado junto. Falas entre aspas no prompt.
- **Prompt negativo:** sem campo próprio documentado. O guia da Kling
  desaconselha listas longas de negativos; mantenha a linha de exclusões curta.
- **1080x1920:** escolha 1080p na geração. Não precisa converter.
- Fonte: https://kling.ai/quickstart/kling-4-model-user-guide

<!--prompts-->
## Muse (Meta)
- **Vídeo:** clipes de 4 a 30 segundos, melhor perto de 10 segundos, só 720p
  (720x1280 no 9:16), 24 fps, com som gerado junto.
- **Encadear takes:** continuar o clipe aprovado a partir do frame final, ou
  usar o último frame como imagem de referência.
- **Prompt negativo:** sem campo próprio documentado. Exclusões dentro do prompt.
- **1080x1920:** converta o vídeo final (seção "Entrega em 1080x1920").
- Quem tem o Muse pode instalar a versão da skill que gera dentro dele.
- Fonte: https://dev.meta.ai/docs/muse-video
<!--/prompts-->

## Outro gerador
Pergunte e anote na ficha do elenco:
1. Quantos segundos cada vídeo pode ter?
2. Em que resolução sai, e se tem 9:16?
3. Aceita imagem inicial? E imagem final?
4. Consegue continuar ou estender um clipe já gerado?
5. Aceita imagens de referência? Quantas?
6. Tem campo de prompt negativo?
7. Gera som junto com o vídeo?
Se o usuário não souber, planeje o mais seguro: takes de 8 segundos, imagem
inicial obrigatória, exclusões dentro do prompt e conversão final para
1080x1920.
