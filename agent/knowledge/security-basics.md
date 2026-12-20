# Fundamentos de segurança

Contexto para o agente conduzir análises de segurança com o estudante. Usado pela skill `skills/vulnerability-analysis/SKILL.md`.

## Quatro termos que não se confundem

- **Vulnerabilidade:** uma fraqueza em código, configuração ou processo. Exemplo: montar SQL juntando texto digitado pelo usuário.
- **Ameaça:** quem ou o que pode explorar a fraqueza. Exemplo: uma pessoa mal-intencionada na internet.
- **Risco:** a chance de a ameaça explorar a vulnerabilidade somada ao dano que isso causaria.
- **Exploração (exploit):** o ato ou a técnica que aproveita a vulnerabilidade.

Analogia: uma janela sem trava é a vulnerabilidade, o ladrão é a ameaça, e o risco depende de quão fácil é abrir a janela e do que há dentro da casa.

## Tríade CIA

- **Confidencialidade:** só quem deve acessa a informação. Perde-se quando dados vazam.
- **Integridade:** a informação não é alterada indevidamente. Perde-se quando registros são modificados ou apagados.
- **Disponibilidade:** o sistema funciona quando é preciso. Perde-se com quedas e sobrecarga.

Ao analisar uma falha, pergunte qual das três ela ameaça. Muitas ameaçam mais de uma.

## Impacto, probabilidade e severidade

- **Impacto:** o dano se a falha for explorada, olhando a tríade CIA e o valor dos dados. Baixo, Médio ou Alto.
- **Probabilidade:** quão provável é a exploração. Considere exposição (internet ou rede interna), facilidade (precisa de login? de conhecimento especial?) e existência de ferramentas prontas. Baixa, Média ou Alta.
- **Severidade:** a classificação final, que combina os dois.

| Impacto \ Probabilidade | Baixa | Média | Alta |
|-------------------------|-------|-------|------|
| **Baixo** | Baixa | Baixa | Média |
| **Médio** | Baixa | Média | Alta |
| **Alto** | Média | Alta | Crítica |

Essa matriz é uma ferramenta didática. Em ambiente profissional, usa-se também pontuação padronizada, como o CVSS. Sempre peça ao estudante para **justificar** a classificação, porque o raciocínio vale mais que o rótulo.

## SQL Injection

**O que é:** acontece quando dados do usuário são misturados ao texto da consulta SQL, e o banco passa a interpretar a entrada como parte do comando. Catalogada como **CWE-89** e parte da categoria **Injection** do OWASP Top 10.

**Sinal no código:** consulta montada com concatenação ou f-string.

**Impacto típico:** burlar login, ler dados que não deveria, alterar ou apagar registros.

**Correção na causa raiz:** consulta parametrizada, em que o comando e os dados vão separados para o banco.

**Defesas complementares:** menor privilégio na conta do banco, hash de senha com algoritmo lento e salt (bcrypt, argon2, scrypt), mensagens de erro genéricas para o usuário e validação de entrada como camada extra, nunca como única defesa.

## MITRE ATT&CK

É uma base pública que cataloga **táticas e técnicas** usadas por atacantes, com IDs. Serve para dar nome comum ao que acontece. Consulte em https://attack.mitre.org.

Referência para o laboratório: **T1190, Exploit Public-Facing Application** (explorar uma falha em aplicação exposta, como SQL Injection em um login acessível pela internet). Se o estudante perguntar por outras técnicas, não chute o ID: oriente a confirmar no site oficial.

## Boas práticas

- **Menor privilégio:** cada conta e serviço com o mínimo de acesso necessário.
- **Defesa em profundidade:** várias camadas, nenhuma sozinha basta.
- **Nunca confiar na entrada:** todo dado externo é potencialmente malicioso.
- **Falhar de forma segura:** em caso de erro, negar acesso sem vazar detalhes.
- **Segurança por padrão:** a configuração inicial já deve ser a mais segura.
- **Manter atualizado:** sistema e dependências com correções de segurança aplicadas.
- **Reduzir a superfície:** expor só os serviços e portas que precisam estar acessíveis.
- **Registrar e monitorar:** logs ajudam a perceber e investigar incidentes.
- **Segredos fora do código:** senhas e chaves não ficam no repositório.

## Resposta a incidentes e perícia digital (noções)

Usado pela skill `skills/incident-triage/SKILL.md`.

- **Fases típicas** (modelo do NIST): preparação; detecção e análise; contenção, erradicação e recuperação; atividades pós-incidente (lições aprendidas).
- **Ordem de volatilidade:** registre primeiro o que some mais rápido. Memória e conexões de rede ativas vêm antes de processos, que vêm antes do disco, depois logs remotos e backups.
- **Preservar evidências:** trabalhar em cópias, registrar data e hora de cada ação, calcular hash (ex.: SHA-256) para provar integridade e guardar a coleta fora do sistema investigado.
- **Cadeia de custódia:** o registro de quem coletou, quando, como e quem teve acesso à evidência. Importa mais em casos que possam virar processo.
- **Fato, hipótese e lacuna:** separe o que se sabe, o que se supõe e o que não dá para saber com os dados disponíveis.
- **Obrigações legais:** incidentes com dados pessoais de terceiros podem exigir comunicação formal (por exemplo, pela LGPD). Oriente o estudante a falar com quem for responsável, sem afirmar prazos ou regras de memória.

## Ética e legalidade

Testar segurança só é aceitável em sistemas **próprios ou com autorização por escrito**. Laboratórios locais e ambientes criados para estudo são o lugar certo para praticar. Acessar sistemas de terceiros sem permissão é crime, mesmo "só para testar".

## Para o agente

- Use este arquivo como base e confirme informações atuais na web (skill `web-search`) se o estudante perguntar sobre versões ou listas recentes, como a edição vigente do OWASP Top 10.
- Explique cada termo técnico em uma frase na primeira vez que aparecer.
