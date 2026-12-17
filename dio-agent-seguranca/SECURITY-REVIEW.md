# Revisao de seguranca

Data: 2026-12-17

## Escopo

Revisao defensiva dos seguintes arquivos de laboratorio:

- `examples/sql-injection/app.py`
- `examples/sql-injection/app_corrigido.py`

O escopo foi limitado ao codigo fornecido. Os exemplos usam SQLite em memoria, credenciais ficticias e nao sao sistemas de producao.

## Metodo

A revisao aplicada seguiu `skills/vulnerability-analysis/SKILL.md` e `agent/knowledge/security-basics.md`. Foi separada evidencia observada de impacto hipotetico e nao foram executadas acoes ofensivas.

O Hermes Agent foi instalado pela instalacao oficial do Windows em 2026-12-17. A configuracao interativa nao pode ser executada pelo console automatizado e nenhum provedor de IA esta conectado. Por isso, esta revisao nao representa uma conversa realizada no Hermes.

## Resultados

| # | Severidade | Arquivo | Linhas | Vulnerabilidade | Confiança |
|---|------------|---------|--------|-----------------|-----------|
| 1 | 🟠 HIGH | examples/sql-injection/app.py | 23-27 | SQL Injection por interpolacao direta dos dados do usuario em uma consulta SQL | 9/10 |

### app.py

**Resumo:** a consulta SQL contem `username` e `password` concatenados por interpolacao em uma f-string e os envia diretamente a `connection.execute`.

**Evidencia:** a vulnerabilidade esta confirmada no proprio trecho de codigo. A entrada controlada pelo usuario passa a fazer parte da estrutura da consulta.

**Impacto:** no laboratorio, o ativo e limitado a uma tabela SQLite ficticia em memoria. Em uma implementacao equivalente com dados reais, poderia haver autenticacao indevida, leitura ou alteracao de registros, conforme arquitetura e privilegios do banco.

**Probabilidade:** alta no fluxo direto deste laboratorio, pois os dados sao recebidos por `input` e incorporados imediatamente ao SQL. A probabilidade em producao permanece indeterminada sem contexto de exposicao e controles.

**Severidade:** alta para o laboratorio, porque a entrada controlada pelo usuario alcanca diretamente o SQL e a probabilidade e alta. A severidade nao foi declarada como critica porque o banco e ficticio, em memoria e sem rede.

**Correcao:** substituir a interpolacao por placeholders e vincular os valores separadamente ao SQLite. Em uma aplicacao real, aplicar armazenamento seguro de senha, privilégio minimo, limite de tentativas, sessao segura, autorizacao no servidor e monitoramento.

**Validacao segura:** validar login correto, senha incorreta, usuario inexistente e entradas contendo aspas como dados. Os quatro testes de `test_login.py` passaram e a sintaxe dos tres arquivos Python foi validada.

### app_corrigido.py

**Resumo:** a consulta parametrizada separa o nome de usuario da sintaxe SQL.

**Evidencia:** `username` e vinculado ao placeholder `?` em uma tupla. A senha derivada usa salt aleatorio, PBKDF2-HMAC-SHA256 e `hmac.compare_digest`.

**Mitigacao:** neste trecho, os parametros impedem que `username` altere a estrutura da consulta. O arquivo corrige especificamente a causa observada em `app.py`; nao demonstra seguranca integral da aplicacao.

**Limitacoes:** faltam no exemplo limite de tentativas, recuperacao segura de conta, sessao, auditoria, controle de cadastro e configuracao de privilegios de banco. Os parametros de PBKDF2 sao didaticos e devem seguir a politica da aplicacao.

Nenhum mapeamento MITRE ATT&CK foi incluido porque nao houve evidencias suficientes de uma tecnica adversaria observada.

## Validacao executada

- Compilacao sintatica dos tres arquivos Python: passou.
- Quatro testes `unittest`: passaram.
- Revisao automatizada defensiva local: realizada.
- Revisao conversacional no Hermes: nao realizada, pois o provedor de IA nao esta conectado.

Os testes e a compilacao validam o laboratorio, nao comprovam que um sistema de producao seja seguro.
