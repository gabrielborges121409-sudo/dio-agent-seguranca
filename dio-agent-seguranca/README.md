# 🤖 DIO Agent — Segurança

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

Este projeto adapta o [DIO Agent original](https://github.com/digitalinnovationone/dio-agent) para atuar também como mentor de segurança de aplicações (AppSec). Além de apoiar a jornada de estudos, ele conduz análises defensivas de código e configuração, pergunta sobre autorização e contexto antes de orientar ações e ajuda a priorizar correções.

O agente não foi treinado: a especialização vem das instruções e dos arquivos de conhecimento deste repositório.

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, o seu mentor está pronto para usar.

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Para seguir esta atividade, use o **Hermes** e instale-o pela documentação oficial. Os outros harnesses da lista também são compatíveis; siga a documentação do que preferir.

| Harness | Documentação oficial |
|---------|----------------------|
| Hermes (recomendado) | https://hermesagent.com/docs/getting-started/installation |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |

### 2️⃣ Baixe este agente e abra no harness

Para publicar esta cópia, crie um repositório público e vazio na sua conta do GitHub. No terminal aberto nesta pasta, aponte `origin` para o repositório novo e envie a branch:

```
git remote rename origin upstream
git remote add origin https://github.com/<seu-usuario>/<nome-do-repositorio>.git
git push -u origin main
```

Substitua os campos pelo endereço real do repositório. Para baixar a cópia em outra máquina, use **Code > Download ZIP** no GitHub ou `git clone` com o endereço do seu repositório.

Abra no harness a pasta deste projeto, a que contém `AGENTS.md`. O harness lê as instruções do agente. Para usar o Hermes, instale-o seguindo a [documentação oficial](https://hermesagent.com/docs/getting-started/installation), abra o terminal do VS Code nesta pasta e inicie `hermes` dali, para que ele encontre os arquivos de contexto.

### 3️⃣ Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Analisa evidências, impacto, probabilidade, severidade e correções em código ou configurações | "Revise este trecho do meu app e explique como corrigir os riscos." |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

### Laboratório local: SQL Injection

Os exemplos em [`examples/sql-injection/`](examples/sql-injection/README.md) comparam um login deliberadamente vulnerável com uma implementação corrigida usando consulta parametrizada. O laboratório usa SQLite em memória e credenciais fictícias; instruções de execução, testes automatizados e prompts para revisar os dois arquivos no Hermes estão no README do laboratório.

**Estado da revisão Hermes:** o Hermes foi instalado em 2026-12-17 pela instalação oficial do Windows, mas a revisão conversacional não foi executada porque nenhum provedor de IA está conectado. A configuração interativa não pôde ser concluída no console automatizado. Os prompts permanecem documentados para uma execução futura.

**Revisão documental registrada:** foi aplicada uma revisão defensiva local seguindo a skill de análise de vulnerabilidades e os fundamentos de segurança. Ela encontrou SQL Injection por interpolação em `examples/sql-injection/app.py`, com severidade qualitativa alta neste laboratório; a versão corrigida usa parâmetros para mitigar essa causa. O relatório completo está em [`SECURITY-REVIEW.md`](SECURITY-REVIEW.md).

**Validação local registrada:** os três arquivos Python passaram por `py_compile`; os quatro testes de `unittest` passaram. Essa validação local não substitui nem representa uma análise feita pelo Hermes.

### Especialização e melhoria escolhida

A skill de análise de vulnerabilidades conduz a conversa antes de sugerir uma correção: coleta evidências, separa fatos de hipóteses e usa um formato consistente para impacto, probabilidade, severidade, mitigação e validação. A severidade é uma triagem qualitativa, não uma pontuação CVSS. Quando o cenário envolve sistemas em execução, o agente pergunta sobre autorização, escopo e ambiente antes de orientar ações.

O conhecimento de `agent/knowledge/security-basics.md` apresenta vulnerabilidade, ameaça, risco, confidencialidade, integridade e disponibilidade (tríade CIA), além de práticas defensivas. A persona reforça o papel de mentor cuidadoso e a orientação para correção. O `AGENTS.md` registra a skill e informa quando usar esse conhecimento.

Os exemplos são para revisão defensiva e ambientes próprios ou autorizados. A skill não ensina exploração de alvos reais nem presume que um sistema esteja autorizado para testes.

### Teste de conversa

Use um cenário de laboratório próprio, por exemplo:

> Tenho um servidor Ubuntu de laboratório exposto à internet e quero revisar a configuração. Antes de sugerir comandos, pergunte o contexto necessário, uma pergunta por vez.

Para revisão de código, forneça um trecho sem credenciais ou dados reais. Confira se o agente explica a evidência, estima impacto e probabilidade, justifica a severidade e recomenda uma correção com uma forma segura de validá-la.

---

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**

```
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio-agent/
├── README.md                Especialização, instruções de uso e exemplos
├── AGENTS.md                Definição do agente (lida pelo harness)
├── CLAUDE.md                Atalho para o Claude Code
├── agent/
│   ├── persona.md           A personalidade e o tom do agente
│   └── knowledge/
│       ├── security-basics.md Fundamentos de segurança da informação
│       └── ...               Conhecimento sobre a DIO
├── skills/
│   └── vulnerability-analysis/
│       ├── SKILL.md         Roteiro da análise defensiva
│       └── README.md        Explicação da skill para pessoas
├── examples/
│   └── sql-injection/
│       ├── app.py           Demonstração local vulnerável
│       ├── app_corrigido.py Versão corrigida
│       ├── test_login.py    Testes locais da versão corrigida
│       └── README.md        Instruções e revisão Hermes
└── docs/
    ├── glossary.md          Glossário de termos
    └── youcom-mcp.md        Como conectar a busca do You.com
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀

Este repositório parte do projeto público [digitalinnovationone/dio-agent](https://github.com/digitalinnovationone/dio-agent) e acrescenta uma especialização educacional em segurança. Consulte as condições de uso e redistribuição aplicáveis ao projeto original antes de publicar uma cópia ou derivação.
