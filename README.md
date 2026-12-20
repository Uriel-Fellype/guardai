# 🤖 DIO Agent

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

> 🛡️ **Esta versão foi especializada em segurança de aplicações (AppSec)** como parte de um Desafio de Projeto. Veja a seção [Especialização em AppSec](#especialização-em-appsec-desafio-de-projeto), com as skills novas, o laboratório e os prints.

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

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

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe o DIO Agent e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/SEU-USUARIO/NOME-DO-REPOSITORIO.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela leva o nome do repositório; pelo .zip, o nome dele seguido de `-main`). O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO.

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
| [Análise de vulnerabilidades](skills/vulnerability-analysis/README.md) | Entende o contexto, avalia impacto, probabilidade e severidade e orienta a correção de falhas de segurança | "Analise este login em Python. Ele é seguro?" |
| [Triagem de incidente](skills/incident-triage/README.md) | Conduz uma suspeita de invasão com calma: preserva evidências, monta a linha do tempo e só então orienta a correção | "Meu servidor de laboratório está estranho e vi um acesso que não reconheço. O que faço primeiro?" |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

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

**🛡️ Análise de vulnerabilidades**

```
Quero analisar a segurança de [um trecho de código, uma aplicação ou um servidor].
- O que ele faz e que dados protege: [ex: login de um app de estudo]
- Onde roda: [máquina local, laboratório, internet]
- É meu ou tenho autorização para testar: [sim ou não]
- Código ou descrição: [cole o código ou descreva o cenário]
```

**🔎 Triagem de incidente**

```
Suspeito de um incidente de segurança em um sistema meu.
- O que me fez suspeitar: [ex: acesso que não reconheço, arquivo alterado, lentidão]
- Que sistema é: [ex: servidor Ubuntu de laboratório, meu computador]
- O que já fiz desde que percebi: [ex: nada, reiniciei, apaguei um arquivo]
Me ajuda a investigar sem destruir evidências.
```

---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio-agent/
├── README.md                Este guia
├── AGENTS.md                Definição do agente (lida pelo harness)
├── CLAUDE.md                Atalho para o Claude Code
├── agent/
│   ├── persona.md           A personalidade e o tom do agente
│   └── knowledge/           O que o agente sabe sobre a DIO
├── skills/                  Uma pasta por skill, cada uma com o seu SKILL.md
├── lab/                     Laboratórios para praticar (ex.: SQL Injection em um login)
└── docs/
    ├── glossary.md          Glossário de termos
    └── youcom-mcp.md        Como conectar a busca do You.com
```

---

## Especialização em AppSec (Desafio de Projeto)

O DIO Agent foi especializado em um mentor de segurança de aplicações. Em vez de responder direto, ele **entende o contexto, avalia impacto, probabilidade e severidade e orienta a correção**. A especialização é feita só com arquivos Markdown (skill, conhecimento e persona), sem treinar modelo.

> **Transparência:** os arquivos da skill, da base de conhecimento e do laboratório foram criados com apoio de IA (Claude) e testados com o agente rodando no Hermes.

### Por que AppSec

Escolhi segurança de aplicações porque é a área em que uma resposta genérica mais atrapalha. Um chat comum, diante de "isso é seguro?", costuma despejar uma lista de vulnerabilidades e comandos sem saber o que o sistema protege, onde roda ou se quem pergunta tem autorização. A mesma falha pode ser crítica em um sistema e irrelevante em outro. A especialização ensina o agente a **perguntar o contexto antes de agir**, a avaliar impacto e probabilidade com uma matriz e a **defender em vez de atacar**: toda demonstração fica em laboratório próprio e termina na correção.

### O que foi acrescentado

| Item | Onde | Para que serve |
|------|------|----------------|
| Skill de análise de vulnerabilidades | [`skills/vulnerability-analysis/`](skills/vulnerability-analysis/README.md) | Roteiro defensivo: contexto, evidência, impacto, probabilidade, severidade, correção e validação |
| Skill de triagem de incidente (melhoria) | [`skills/incident-triage/`](skills/incident-triage/README.md) | Conduz uma suspeita de invasão com foco em preservar evidências antes de agir |
| Base de conhecimento | [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | Vulnerabilidade, ameaça, risco, tríade CIA, matriz de severidade, SQL Injection, MITRE ATT&CK e boas práticas |
| Persona | [`agent/persona.md`](agent/persona.md) | Seção "Quando o assunto é segurança": pergunta antes de agir, defende em vez de atacar |
| Registro das skills | [`AGENTS.md`](AGENTS.md) | Linhas na tabela de skills e o novo arquivo de conhecimento |
| Laboratório | [`lab/sql-injection/`](lab/sql-injection/README.md) | Login vulnerável a SQL Injection, versões corrigidas e testes |

### O laboratório

| Arquivo | O que é |
|---------|---------|
| `app.py` | Login **vulnerável**: o SQL é montado juntando o que a pessoa digitou |
| `app_fixed.py` | Versão corrigida: consulta parametrizada, hash `scrypt` com salt e comparação em tempo constante |
| `test_login.py` | Testes: o ataque passa no `app.py` e é barrado no `app_fixed.py` |

```bash
cd lab/sql-injection
pip install pytest
python -m pytest -v    # resultado esperado: 12 passed
```

### Como foi feito, com prints

**1. O agente lê o `AGENTS.md` e reconhece as skills.** Ele se apresenta como DIO Agent e lista as oito skills da tabela, incluindo `vulnerability-analysis` e `incident-triage`.

![Agente listando as skills](docs/prints/01-abertura-skills.png)

**2. Análise do login vulnerável.** O agente leu `lab/sql-injection/app.py`, apontou a f-string que monta o SQL como causa raiz (CWE-89), relacionou a falha à técnica **T1190 (Exploit Public-Facing Application)** do MITRE ATT&CK, notou as senhas em texto puro e pediu a minha estimativa de impacto e probabilidade, sem entregar a classificação pronta.

![Análise do app.py](docs/prints/02-analise-app-py.png)

**3. Impacto, probabilidade e severidade.** Estimei impacto Alto e probabilidade Alta; pela matriz do `security-basics.md`, a severidade é **Crítica**. O agente confirmou e passou para a correção, pedindo que eu propusesse o ajuste.

![Severidade](docs/prints/03-severidade.png)

**4. Nova varredura.** Pedi a nova varredura da versão corrigida e o agente analisou o `app_fixed.py`: o **SQL Injection está mitigado** (nenhuma f-string nas consultas, placeholders `?` e os quatro payloads retornam `False`). Riscos que restam, segundo o agente: sem limite de tentativas (força bruta, **T1110**), enumeração de usuários por tempo de resposta, falta de log e banco em memória.

![Nova varredura](docs/prints/04-nova-varredura.png)

**5. Plano de teste.** Antes de rodar, o agente explicou o que esperar: o payload `admin' --` funciona no `app.py`, mas `' OR '1'='1` sozinho não, porque a condição de senha continua ativa; e que login legítimo e senha errada precisam servir de controle nos dois arquivos.

![Plano de teste](docs/prints/05-plano-de-teste.png)

**6. Testes com `pytest`.** A suíte de `test_login.py` passou (**12 testes**). O agente explicou que o teste `test_vulnerable_app_is_bypassed` passa porque **demonstra** a falha no `app.py`, e não porque o código seja seguro.

![Testes passando](docs/prints/06-testes-pytest.png)

**7. Cenário de servidor Ubuntu exposto.** O agente disse que "o primeiro passo não é comando, é escopo": listou o roteiro (o que o servidor faz, o que deveria estar exposto, quem acessa, portas em escuta, firewall, SSH e contas, atualizações e logs) e fez a primeira pergunta, se o servidor é meu ou autorizado e se é um laboratório sem dados reais.

![Cenário do servidor](docs/prints/07-cenario-servidor.png)

**8. Primeiro comando: só leitura.** Depois que respondi que o servidor é meu, de laboratório e sem dados reais, o agente sugeriu `ss -tulpn`, um comando que apenas lista o que está escutando e não altera nada. Ele explicou o que cada opção faz, a diferença entre `0.0.0.0` (potencialmente acessível da internet) e `127.0.0.1` (só dentro da máquina), o que vai procurar na saída (serviços inesperados, banco de dados exposto, portas de administração) e a alternativa `netstat -tulpn`. Pediu também que eu trocasse os IPs públicos por `<IP>` antes de colar a saída.

![Comando de leitura](docs/prints/08-comando-de-leitura.png)

### Como reproduzir

1. Instale o [Hermes](https://hermes-agent.nousresearch.com/docs) (no Windows, via WSL2) e rode `hermes setup`.
2. Abra a pasta deste projeto e rode `hermes`.
3. Comece a sessão com: *"Leia o arquivo AGENTS.md desta pasta e siga as instruções dele."*
4. Peça: *"Analise o arquivo lab/sql-injection/app.py como especialista em AppSec, seguindo a skill vulnerability-analysis."*

### Observações e limitações

- **Modelo:** as primeiras conversas usaram `gemini-3.8-flash`. O plano gratuito do Gemini atingiu o limite de uso e o Hermes avisou que ele não sustenta uma sessão de agente; as demais usaram o modelo gratuito `solar-mini-4-5:free`, via Nous Portal.
- **Skills:** pelo banner de inicialização, o Hermes não listou as skills do repositório entre as suas skills nativas; o agente as encontrou ao ler o `AGENTS.md`, que manda abrir o `SKILL.md` correspondente.
- **Números de linha:** a numeração citada pelo agente pode divergir da do arquivo. Confira sempre com `grep -n`.
- **Triagem de incidente:** a skill está registrada e o agente a lista (print 1), mas ainda não registrei uma conversa de teste com ela.

### O que aprendi e o que melhoraria

- Uma skill boa define **ordem de raciocínio** (contexto, evidência, impacto, probabilidade, severidade, correção, validação), e não uma lista de respostas. Foi isso que fez o agente pedir a minha estimativa de severidade antes de dar a dele (prints 2 e 3) e começar o cenário do servidor pelo escopo, não por comando (prints 7 e 8).
- A persona e o `AGENTS.md` precisam repetir os limites defensivos (autorização, laboratório, nada de atacar terceiros), porque a skill só entra quando o agente a abre.
- Os testes com `pytest` transformaram "parece corrigido" em evidência: o mesmo ataque passa no `app.py` e é barrado no `app_fixed.py`.
- **O que melhoraria:** registrar uma conversa de teste da skill `incident-triage` e uma comparação com um chat genérico, e acrescentar à skill uma etapa de limite de tentativas e log, os riscos que o agente apontou como restantes no print 4.

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀
