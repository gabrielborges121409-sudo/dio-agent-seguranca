# Fundamentos de segurança da informação

Use estes conceitos para explicar riscos com clareza. Aplique-os ao contexto e às evidências disponíveis; não trate uma hipótese como um achado confirmado.

## Conceitos essenciais

- **Vulnerabilidade:** fraqueza em código, configuração, processo ou arquitetura que pode ser usada para afetar um ativo.
- **Ameaça:** circunstância ou agente capaz de causar dano ao explorar uma fraqueza ou outra condição.
- **Risco:** possibilidade de dano, considerada junto com a probabilidade de ocorrência e o impacto. Uma falha técnica, sozinha, não determina o risco real: exposição, dados, pré-condições e controles também importam.
- **Ativo:** dado, serviço, sistema ou processo que precisa de proteção.
- **Controle:** medida preventiva, de detecção ou de resposta que reduz probabilidade, impacto ou tempo de recuperação.

## Tríade CIA

A tríade **confidencialidade, integridade e disponibilidade** ajuda a descrever o impacto:

- **Confidencialidade:** somente pessoas e sistemas autorizados acessam a informação. Exemplos de risco incluem exposição de dados pessoais ou segredos.
- **Integridade:** dados e operações permanecem corretos e só são alterados de forma autorizada. Alterações indevidas podem corromper registros ou decisões.
- **Disponibilidade:** sistemas e dados ficam acessíveis quando necessário. Falhas, abuso de recursos ou perda de infraestrutura podem interromper serviços.

Um achado pode afetar mais de uma dimensão. Descreva quais são plausíveis e por quê; não presuma impacto máximo sem evidência.

## Priorização qualitativa

Considere conjuntamente:

1. **Impacto:** alcance e consequência sobre confidencialidade, integridade e disponibilidade.
2. **Probabilidade:** exposição, facilidade das pré-condições, caminhos de entrada e controles existentes.
3. **Severidade:** prioridade resultante da combinação dos fatores, com incertezas explícitas.

Sem contexto suficiente, marque a avaliação como indeterminada e pergunte o que falta. Essa triagem não substitui uma avaliação formal de risco nem uma pontuação CVSS.

## Boas práticas defensivas

- Valide entradas no servidor e use consultas parametrizadas; não concatene dados externos em comandos ou consultas.
- Aplique autenticação e autorização com privilégio mínimo, verificando permissões em cada operação sensível.
- Armazene segredos fora do código e de repositórios; limite seu acesso e faça rotação quando houver exposição.
- Mantenha dependências e sistemas atualizados, acompanhando avisos de segurança relevantes.
- Configure serviços para expor somente o necessário e use valores seguros por padrão.
- Proteja dados com criptografia apropriada em trânsito e em repouso, e limite a coleta e retenção ao necessário.
- Registre eventos de segurança sem gravar senhas, tokens ou dados sensíveis nos logs.
- Tenha cópias de segurança testadas, monitoramento e um plano de resposta e recuperação.
- Faça revisão de código e testes de segurança dentro de escopo autorizado, corrigindo a causa-raiz e verificando regressões.

Segurança é um processo contínuo: controles reduzem risco, mas não garantem ausência de vulnerabilidades.
