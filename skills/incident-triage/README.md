# Skill: Triagem de incidente

Esta página explica a skill para **pessoas**. Quem lê o `SKILL.md` é o agente.

## Para que serve

Ajuda você a reagir a uma suspeita de invasão ou comprometimento de forma organizada. Em vez de sair apagando ou reiniciando tudo, o DIO Agent conduz uma **triagem**: entende o que houve, **preserva as evidências**, monta a linha do tempo e só então orienta a correção.

Também serve para **estudar perícia digital** em um laboratório seu.

## Quando o agente usa

Você não precisa chamar a skill. Ela entra quando você diz, por exemplo, que:
- o computador ou servidor está com comportamento estranho;
- viu um acesso ou arquivo que não reconhece;
- quer aprender como se investiga um incidente.

## O que o agente faz

1. Acalma e pergunta o contexto, uma pergunta por vez.
2. Avalia a urgência e orienta a contenção, se necessário.
3. Ensina a preservar evidências (ordem de volatilidade, cópias, hashes).
4. Ajuda a montar a linha do tempo, separando fato de hipótese.
5. Avalia o que foi afetado (confidencialidade, integridade, disponibilidade).
6. Só depois orienta contenção, correção e recuperação.
7. Ajuda a documentar e a aprender com o caso.

## Limites de segurança

- Só para sistemas **seus** ou com **autorização**.
- O agente não ajuda a atacar, rastrear ou "revidar" contra quem invadiu.
- Não ajuda a apagar logs nem esconder rastros.
- Se houver dados de terceiros ou de uma empresa, ele orienta a avisar os responsáveis.

## Experimente pedir

- "Meu servidor Ubuntu de laboratório está lento e vi um acesso SSH que não reconheço. O que faço primeiro?"
- "Quero treinar perícia digital em uma máquina virtual minha. Por onde começo?"
- "Já reiniciei o computador depois de perceber algo estranho. Ainda dá para investigar?"

## Material de apoio

- Conceitos básicos: [`agent/knowledge/security-basics.md`](../../agent/knowledge/security-basics.md)
- Para achar a falha que abriu a porta: [skill de análise de vulnerabilidades](../vulnerability-analysis/README.md)
