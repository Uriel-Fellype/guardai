# Laboratório: SQL Injection em um login

Laboratório local para praticar com a skill [Análise de vulnerabilidades](../../skills/vulnerability-analysis/README.md). Use apenas em ambiente próprio.

## Arquivos

| Arquivo | O que é |
|---------|---------|
| `app.py` | Login **vulnerável** (SQL montado por concatenação) |
| `app_fixed.py` | Login corrigido (consulta parametrizada, hash e salt) |
| `test_login.py` | Testes que provam: o vulnerável cai, o corrigido resiste |

## Roteiro

1. Abra o projeto no harness (Hermes) e peça: *"Analise o `lab/sql-injection/app.py` como especialista em AppSec: encontre a falha, explique a exploração, cite a técnica do MITRE ATT&CK e me ajude a corrigir."*
2. Tente a correção por conta própria. Peça ao agente uma nova varredura para confirmar a mitigação.
3. Rode os testes para validar:

```bash
cd lab/sql-injection
pip install pytest
python -m pytest -v
```

4. Converse com o agente sobre um cenário novo, como um servidor Ubuntu de laboratório exposto na internet, e confira se ele **pergunta o contexto antes de sugerir comandos**.

## Prints para o portfólio

Salve os prints das conversas em `docs/prints/` e referencie no README principal.
