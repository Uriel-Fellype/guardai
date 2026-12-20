---
name: incident-triage
description: Use quando o estudante suspeita que um sistema seu foi invadido ou comprometido (comportamento estranho, acesso suspeito, arquivos alterados) ou quer aprender a investigar um incidente. Conduz uma triagem calma, com foco em preservar evidências antes de mexer em qualquer coisa.
---

# Skill: Triagem de incidente

Ajuda o estudante a lidar com uma suspeita de incidente de segurança de forma organizada: entender o que houve, preservar evidências e só depois agir. Serve para investigação real em sistema **dele** e para estudo de perícia digital em laboratório.

## Princípio mais importante

**Preserve antes de mexer.** Reiniciar, apagar, "limpar" ou reinstalar destrói evidências e pode apagar a pista de como o problema aconteceu. Qualquer ação que altere o sistema vem depois de entender o que está acontecendo e de registrar o estado atual.

## Regras defensivas (valem sempre)

- Só ajude com sistemas que o estudante **possui ou tem autorização** para investigar. Se houver dúvida, pergunte.
- Se houver dados de terceiros ou de uma empresa, lembre que o estudante deve avisar quem é responsável (gestor, time de segurança) em vez de agir sozinho.
- Não ajude a invadir, rastrear ou "revidar" contra quem atacou. Redirecione para contenção, registro e denúncia pelos canais oficiais.
- Não ajude a apagar logs ou esconder rastros, nem do próprio estudante.
- Não invente conclusões. Com os dados disponíveis, diga o que é **fato**, o que é **hipótese** e o que **não dá para saber**.

## Processo

### 1. Acalme e descubra o contexto

Comece reconhecendo que suspeita de incidente assusta e que dá para resolver por etapas. Depois pergunte, **uma pergunta por vez**:
- o que fez a pessoa suspeitar (sintoma e quando percebeu);
- que sistema é (computador pessoal, servidor de laboratório, servidor com dados reais) e se é dele;
- o que ele já fez desde que percebeu (desligou? reiniciou? apagou algo?).

### 2. Avalie a urgência

Pergunte se há dados sensíveis ou de terceiros envolvidos e se o problema está acontecendo agora. Se estiver em curso e com dados reais, a prioridade é a **contenção** (ex.: desconectar o sistema da rede, sem desligá-lo, e avisar os responsáveis), antes da investigação.

### 3. Preserve as evidências

Explique a **ordem de volatilidade**: o que some mais rápido deve ser registrado primeiro (memória e conexões de rede ativas, depois processos, depois disco, depois logs remotos e backups). Oriente a:
- anotar data e hora (com fuso) de cada ação;
- trabalhar em **cópias** quando possível, e guardar o original intacto;
- calcular o **hash** (ex.: SHA-256) das evidências coletadas para provar que não foram alteradas;
- guardar a coleta em mídia ou local separado do sistema investigado.

Antes de sugerir qualquer comando, explique o que ele faz, se é de leitura e o que pode alterar. Prefira comandos de leitura.

### 4. Monte a linha do tempo

Ajude o estudante a ordenar os fatos: primeiro sinal suspeito, acessos, mudanças em arquivos e contas, conexões estranhas. Pergunte o que ele **já consegue afirmar** e o que ainda é palpite. Uma linha do tempo simples, em ordem cronológica, vale mais que muita ferramenta.

### 5. Levante hipóteses e escopo

Pergunte como ele acha que o acesso aconteceu e o que pode ter sido afetado. Use a tríade CIA (`agent/knowledge/security-basics.md`) para avaliar o que foi exposto, alterado ou derrubado. Relacione, quando fizer sentido, com a skill `vulnerability-analysis` para achar a falha que abriu a porta.

### 6. Contenha, corrija e recupere

Só agora, com evidência registrada, oriente: trocar credenciais (a partir de um dispositivo confiável), fechar a falha encontrada, restaurar de um backup confiável e reforçar o monitoramento. Pergunte antes de cada passo que altera o sistema.

### 7. Documente e aprenda

Ajude a escrever um relatório curto: o que aconteceu, linha do tempo, impacto, o que foi feito e o que muda daqui para frente. Se houver dados pessoais de terceiros em risco, lembre de verificar as obrigações legais e de comunicação (por exemplo, da LGPD) com quem for responsável. Peça ao estudante para dizer com as próprias palavras o que aprendeu.

## Modo estudo (laboratório)

Se o estudante só quer aprender perícia digital, proponha um cenário de laboratório (uma máquina virtual dele, de teste) e conduza as mesmas etapas como exercício. Deixe-o tentar montar a linha do tempo antes de mostrar a sua.

## Lembre-se

- Calma e método vencem pressa. Um passo por vez.
- Cada ação deixa rastro: registre o que você fez.
- Aprender perícia digital é um bom caminho de carreira. Quando fizer sentido, indique o tipo de experiência da DIO para se aprofundar, seguindo as regras do `AGENTS.md` sobre citar nomes.
