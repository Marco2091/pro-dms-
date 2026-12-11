# 🌍 Quiz do Clima

**Autor:** Marco Antonio Alves Góes ([@Marco2091](https://github.com/Marco2091))

Um quiz sobre mudanças climáticas, feito em Python, que roda no terminal e também como bot de Discord. Projeto desenvolvido para o hackathon, com o tema clima.

## 📌 Descrição do projeto

O objetivo do projeto é ensinar, de forma rápida e divertida, conceitos básicos sobre o clima: efeito estufa, pegada de carbono, energia e o que cada pessoa pode fazer no dia a dia.

Possíveis aplicações:

- Atividades de educação ambiental em escolas e cursos.
- Dinâmicas em comunidades de Discord e grupos de estudo.
- Revisão de conteúdo antes de provas e apresentações.
- Complemento da calculadora de pegada de carbono do projeto, que mostra o impacto de cada hábito.

## ⚙️ Funções e recursos

- **15 perguntas** de múltipla escolha, divididas em 5 categorias:
  - Efeito estufa
  - Pegada de carbono
  - Energia
  - Brasil e acordos
  - Ações do dia a dia
- **Alternativas embaralhadas** a cada partida, então a resposta certa muda de posição.
- **Modo terminal:** responde com as letras `a` a `d` e recebe o resultado na hora.
- **Modo Discord:** comando `.quiz` (5 perguntas) ou `.quiz 10` (de 1 a 15), com botões **A, B, C, D**.
  - Só quem iniciou o quiz consegue responder.
  - Tempo limite de 60 segundos por pergunta.
- **Placar por categoria** no final, com a lista do que vale revisar (categorias com menos de 70% de acerto).

## 🎬 Demonstrando como funciona

Exemplo no terminal:

```text
Pergunta 1/15 [Efeito estufa]
Qual gás de efeito estufa é liberado pela pecuária e pelo cultivo de arroz?
a) Hélio
b) Metano (CH4)
c) Argônio
d) Neônio
Sua resposta (a-d): b
Correto!

========================================
Você acertou 12 de 15.
- Efeito estufa: 4/4
- Pegada de carbono: 2/3
- Energia: 2/3
- Brasil e acordos: 2/3
- Ações do dia a dia: 2/2
Vale revisar: Energia
```

> Dica: grave um GIF ou tire prints do quiz no Discord e adicione aqui.

## 🚀 Instalação e uso

**Requisitos:** Python 3.8 ou mais novo.

1. Baixe ou clone o projeto e abra a pasta no terminal.
2. Instale a dependência:

   ```bash
   pip install -r requirements.txt
   ```

3. Rode no terminal:

   ```bash
   python quiz_hackathon.py terminal
   ```

### Usando no Discord

1. No [Portal de Desenvolvedores do Discord](https://discord.com/developers/applications), crie uma aplicação e, na aba **Bot**, copie o token.
2. Ainda na aba **Bot**, ligue a opção **Message Content Intent**.
3. Em **OAuth2 → URL Generator**, marque `bot` e as permissões de enviar e ler mensagens. Abra o link gerado para convidar o bot ao seu servidor.
4. No arquivo `quiz_hackathon.py`, coloque o seu token na constante `TOKEN`.
5. Rode:

   ```bash
   python quiz_hackathon.py discord
   ```

6. No servidor, digite `.quiz`.

> ⚠️ **Nunca publique o seu token.** Quem tiver o token controla o bot. O código vem com `SEU_TOKEN_AQUI`; coloque o seu token só na sua cópia local e não envie essa versão para o GitHub.

## 💬 Feedback

Sugestões, erros e ideias são bem-vindos:

- Abra uma **issue** no repositório descrevendo o problema ou a ideia.
- Quer contribuir? Faça um **fork**, crie sua melhoria e abra um **pull request**.
- Para acrescentar perguntas, edite a lista `PERGUNTAS` em `quiz_hackathon.py`. A primeira alternativa de cada pergunta é a correta, e o programa embaralha na hora de mostrar.

## ✅ Conclusão

Entender o clima é o primeiro passo para agir por ele. O Quiz do Clima transforma conteúdo que pode parecer difícil em um jogo curto, que funciona onde as pessoas já estão: no terminal e no Discord. Ele pode ser usado em aulas, comunidades e eventos, e é fácil de ampliar com novas perguntas e novos temas.
