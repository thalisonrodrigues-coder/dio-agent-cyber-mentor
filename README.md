### Ambiente e execução no harness
Clonei o repositório base `digitalinnovationone/dio-agent`, instalei e configurei o **Hermes** via script oficial no ambiente de laboratório (`nous/welcome`, telemetria desativada e sem execução automática em segundo plano no arranque) e abri o agente com o terminal posicionado na raiz do projeto (`~/dio-agent`).

### Teste inicial, correção e validação (`app.py`)
Criei um script simples de login em laboratório (`app.py`) usando SQLite com concatenação direta de entradas do usuário na query SQL, propositalmente vulnerável a **SQL Injection**.

Em seguida, pedi ao Hermes (atuando como especialista em AppSec) que:
- Identificasse a falha no código;
- Explicasse como a exploração ocorre na prática;
- Mapeasse a técnica correspondente no **MITRE ATT&CK**;
- Reescrevesse o código de forma segura.

Na análise, o agente identificou o **SQL Injection**, relacionou o cenário ao **MITRE ATT&CK (`T1190` – Exploit Public-Facing Application)** e ao **CWE-89**, e reescreveu o `app.py` utilizando **consulta parametrizada (`?`)** com a tupla `(usuario, senha)` e `contextlib.closing` para o gerenciamento seguro da conexão SQLite.

Após a correção, a validação confirmou que entradas com caracteres especiais deixam de alterar a lógica da consulta SQL, mitigando a vulnerabilidade. Como melhoria futura registrada na revisão, fica a adoção de hash seguro para senhas (em vez de comparação direta em texto puro).

### Especialização do agente em Cibersegurança
Para transformar o DIO Agent em um mentor de cibersegurança sem treinar nenhum modelo, adicionei e ajustei apenas arquivos de instrução e conhecimento:

- **`skills/vulnerability-analysis/SKILL.md`:** roteiro defensivo com frontmatter (`name` e `description`) que obriga o agente a coletar contexto antes de sugerir comandos, avaliar **impacto**, **probabilidade** e **severidade**, orientar correções seguras e validar a mitigação.
- **`skills/vulnerability-analysis/README.md`:** documentação legível para pessoas explicando o propósito e o uso da skill.
- **`agent/knowledge/security-basics.md`:** base de conhecimento com os conceitos de vulnerabilidade, ameaça, risco, tríade **CID** (Confidencialidade, Integridade e Disponibilidade) e boas práticas defensivas.
- **`agent/persona.md`:** adição da postura consultiva e educativa de mentor de cibersegurança.
- **`AGENTS.md`:** inclusão de `agent/knowledge/security-basics.md` na base de conhecimento e registro da skill `vulnerability-analysis` na tabela de skills para orientar o roteamento do agente em cenários de segurança.

### Teste de postura consultiva e triagem de contexto
Para validar a especialização, testei um cenário de laboratório envolvendo um servidor Ubuntu exposto na internet:

- **Antes de recarregar a sessão com a nova skill:** o agente já adotou postura defensiva (contenção, preservação de evidências e comandos de leitura), mas entregou um roteiro completo antes de coletar o contexto e fez apenas uma pergunta ao final.
- **Com a nova sessão e a skill `vulnerability-analysis` carregada:** o agente leu automaticamente `agent/persona.md`, `agent/knowledge/security-basics.md` e `skills/vulnerability-analysis/SKILL.md`. Em vez de sugerir comandos no escuro, iniciou uma triagem defensiva explicando a diferença entre exposição e comprometimento, e começou coletando o contexto passo a passo (orientando ainda a não compartilhar IP público nem credenciais).

### Melhoria escolhida: trilha de estudos do zero com regras anti-alucinação e foco
Como melhoria adicional, criei a skill `cyber-study-path` (`skills/cyber-study-path/SKILL.md` e `skills/cyber-study-path/README.md`) e a registrei no `AGENTS.md`. A proposta organiza o aprendizado do zero em fases curtas com critério prático, exige triagem inicial de base e rotina antes de fechar o plano e impõe regras explícitas para evitar invenção de ferramentas/referências e perda de foco.
