# Demonstração local: SQL Injection

Este laboratório compara um exemplo vulnerável (`app.py`) com uma versão corrigida (`app_corrigido.py`). Ambos usam somente SQLite em memória, uma conta fictícia e nenhuma conexão de rede. São materiais educacionais: não reutilize o exemplo vulnerável em aplicações reais.

## Executar

No PowerShell, a partir da raiz do repositório:

```powershell
python .\examples\sql-injection\app.py
python .\examples\sql-injection\app_corrigido.py
```

Nos dois exemplos, a conta fictícia é `alice` e a senha é `senha-de-laboratorio`. O banco é recriado na memória a cada execução.

Para validar os casos básicos da versão corrigida:

```powershell
python -m unittest discover -s .\examples\sql-injection -p "test_*.py" -v
```

## O que observar

- Em `app.py`, a consulta SQL incorpora os valores recebidos por interpolação de texto. Isso mistura dados com a estrutura do comando e pode permitir que uma entrada altere o significado da consulta.
- Em `app_corrigido.py`, a consulta usa placeholders e passa os valores separadamente ao SQLite. A senha não é armazenada em texto puro: o exemplo deriva um hash com salt aleatório e `PBKDF2-HMAC-SHA256`.
- Os testes cobrem login válido, senha incorreta, usuário inexistente e um nome de usuário contendo aspas tratado como dado. Eles não substituem uma revisão de segurança completa.

O hash e os parâmetros demonstrados são didáticos. Um sistema real também precisa de controles de cadastro, limitação de tentativas, gerenciamento seguro de sessão, proteção contra abuso e armazenamento de credenciais adequado à política da aplicação.

## Revisão pelo DIO Agent no Hermes

Abra o terminal do VS Code na raiz do repositório, inicie o Hermes com `hermes` e peça uma análise separada de cada arquivo. Não rode o exemplo vulnerável fora deste laboratório local.

Prompt para `app.py`:

> Revise `examples/sql-injection/app.py` com a skill de análise de vulnerabilidades. Este é um laboratório local meu, sem conexão de rede. Identifique a evidência no código, explique a causa sem fornecer instruções de exploração, avalie impacto, probabilidade e severidade com as limitações explícitas, e sugira a correção. Se houver correspondência verificável com MITRE ATT&CK, explique o que ela representa; não force um mapeamento.

Prompt para `app_corrigido.py`:

> Agora revise `examples/sql-injection/app_corrigido.py` no mesmo escopo. Verifique se a consulta parametrizada mitiga a causa de SQL Injection neste trecho, cite a evidência, aponte limitações do exemplo e sugira como validar a correção com testes locais seguros. Não conclua que o sistema inteiro está seguro.

Registre os resultados reais da conversa e a data nesta seção depois de executar os prompts. Não declare que a varredura foi realizada sem executá-la.

**Status neste ambiente:** o Hermes foi instalado em 2026-12-17 pela instalação oficial do Windows, mas nenhuma revisão conversacional foi executada porque não há provedor de IA conectado. A configuração interativa não pôde ser concluída no console automatizado. Os prompts acima continuam prontos para uso após conectar um provedor.

**Revisão documental realizada:** foi aplicada uma revisão defensiva local seguindo a skill de análise de vulnerabilidades. Ela confirmou SQL Injection por interpolação no `app.py` e verificou a mitigação por consulta parametrizada no `app_corrigido.py`. Os detalhes estão em [`SECURITY-REVIEW.md`](../../SECURITY-REVIEW.md).

**Validação local executada:** compilação sintática dos três arquivos Python e quatro testes `unittest`; todos passaram. Isso valida o código demonstrativo, não substitui uma revisão conversacional no Hermes nem comprova segurança sistêmica.
