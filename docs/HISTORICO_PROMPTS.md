# Histórico de prompts e solicitações

Este arquivo deve ser lido com [VALIDACAO.md](VALIDACAO.md#rastreabilidade-de-solicitações-e-implementações). O procedimento permanente está em [AGENTS.md](../AGENTS.md#rastreabilidade-permanente-de-desenvolvimento).

## Convenções e limites

- `DEV-AAAA-NNN`: solicitação formal, sequência estável por ano. `DEV-2026-001` inaugura o protocolo; próximo ID livre: `DEV-2026-006`, sujeito à conferência do arquivo no início da tarefa.
- `RETRO-AAAA-NNN`: índice retrospectivo criado nesta intervenção. Sua numeração não significa ordem exata dos pedidos originais.
- Prompt disponível é transcrito após sanitização explícita; imagens e documentos privados não são incorporados. Prompt indisponível recebe apenas resumo verificável. Nunca inferir acesso a outras conversas.
- Horário de commit, teste ou registro não é horário de recebimento do pedido. Critérios retrospectivos abaixo foram derivados das evidências técnicas e não são apresentados como texto original do usuário.
- IMPLEMENTADO, TESTADO, VALIDADO MANUALMENTE, PENDENTE e BLOQUEADO são dimensões independentes. APROVADO/REPROVADO/NÃO TESTADO/BLOQUEADO qualificam cada verificação em VALIDACAO.md. Resultado histórico não é reexecução atual.
- Commit de consolidação pode conter várias intervenções; não atribuir a ele testes executados após o commit nem supor um commit exclusivo de cada subentrega.

## Índice

| ID | Solicitação | Origem | Commit associado |
|---|---|---|---|
| [DEV-2026-001](#dev-2026-001) | Protocolo permanente de rastreabilidade | Anexo disponível, sanitizado | Sem commit; não autorizado |
| [DEV-2026-002](#dev-2026-002) | Salvar protocolo no GitHub | Mensagem atual; autorização posterior | Consolidação de DEV-2026-001 |
| [DEV-2026-003](#dev-2026-003) | Reenvio e conferência do protocolo | Anexo idêntico ao original | Entrega local sobre `6b1c591` |
| [DEV-2026-004](#dev-2026-004) | Decisões de produto para próxima intervenção | Mensagem integral disponível | Planejamento local; sem commit |
| [DEV-2026-005](#dev-2026-005) | Editor em tempo real, altura e aluno | Anexo integral sanitizado | Implementação local sobre `6b1c591` |
| [RETRO-2026-001](#retro-2026-001) | MVP 1 | Reconstrução técnica | `97fd03c` |
| [RETRO-2026-002](#retro-2026-002) | Observabilidade e diagnóstico | Reconstrução técnica | `426db95` |
| [RETRO-2026-003](#retro-2026-003) | Editor visual de templates | Reconstrução técnica | `e90aeee` |
| [RETRO-2026-004](#retro-2026-004) | Inicializador Windows | Reconstrução técnica | `e90aeee` |
| [RETRO-2026-005](#retro-2026-005) | Editor semântico | Reconstrução técnica | `e90aeee` |
| [RETRO-2026-006](#retro-2026-006) | Integração de textos pedagógicos | Reconstrução técnica | `e90aeee` |
| [RETRO-2026-007](#retro-2026-007) | Preenchimento automático de textos | Contexto atual, sanitizado | `745eb02` |
| [RETRO-2026-008](#retro-2026-008) | Seleção e troca de projetos | Contexto atual, sanitizado | `08210f9` |
| [RETRO-2026-009](#retro-2026-009) | Consolidação no GitHub | Contexto atual, sanitizado | `e90aeee` |

<a id="dev-2026-001"></a>

## DEV-2026-001 — Protocolo permanente de rastreabilidade

- Data de registro: 2026-11-21T10:17:03-03:00 (America/Sao_Paulo). Pedido recebido no contexto de 2026-11-21; horário exato de recebimento não disponível.
- Origem: anexo textual fornecido pelo usuário nesta conversa; corpo integral abaixo, com o caminho absoluto do projeto substituído por `[RAIZ_DO_PROJETO]`. A localização privada do anexo não é persistida.
- Objetivo: relacionar solicitações, requisitos, implementações, arquivos, testes, problemas, versões e pendências, permitindo continuidade por outro agente.
- Critérios de aceitação: histórico com IDs únicos; retrospectiva baseada em evidências; seção recíproca de validação; instruções permanentes em AGENTS.md; links válidos; histórico anterior intacto; ausência de dados privados novos; nenhuma mudança funcional; nenhum commit ou push nesta intervenção.
- Status: IMPLEMENTADO localmente; TESTADO por verificação documental; VALIDADO MANUALMENTE em navegador: NÃO TESTADO (não aplicável à mudança documental); PENDENTE de decisão do usuário sobre commit; BLOQUEADO: não. Commit não solicitado não é falha técnica.
- Base: `08210f9438652a11acb0568016318063f3c4d1b1`; commit final: inexistente, não autorizado.
- Validação e arquivos: [DEV-2026-001 em VALIDACAO.md](VALIDACAO.md#dev-2026-001).

### Prompt original completo, sanitizado

```text
# MELHORIA INCREMENTAL — RASTREABILIDADE DE PROMPTS, IMPLEMENTAÇÕES E VALIDAÇÕES

Atue como engenheiro de software sênior especializado em documentação técnica, rastreabilidade de requisitos, Git e desenvolvimento assistido por IA.

Projeto:
`[RAIZ_DO_PROJETO]`

## OBJETIVO

Implementar um protocolo permanente de rastreabilidade entre:

1. Solicitações e prompts enviados pelo usuário ao Codex.
2. Funcionalidades solicitadas.
3. Alterações efetivamente realizadas no código.
4. Arquivos criados e modificados.
5. Testes e validações executados.
6. Problemas identificados e correções.
7. Commits e versões do Git.
8. Pendências e próximos passos.

O objetivo é permitir que outra instância de IA, recebendo `docs/VALIDACAO.md` e `docs/HISTORICO_PROMPTS.md`, compreenda precisamente o histórico e o estado atual do desenvolvimento.

## 1. INSPEÇÃO INICIAL

Antes de modificar os documentos:

- Ler `AGENTS.md`.
- Ler integralmente `docs/VALIDACAO.md`.
- Consultar `README.md` e documentação relacionada.
- Examinar o histórico recente do Git.
- Identificar o estado atual da árvore de trabalho.
- Consultar os testes e registros de diagnóstico disponíveis.

Preservar integralmente o histórico de validação existente.

Não modificar funcionalidades do software nesta tarefa.

## 2. HISTÓRICO DE PROMPTS

Criar:

`docs/HISTORICO_PROMPTS.md`

Cada solicitação deverá possuir um identificador único e estável, por exemplo:

`DEV-2026-001`

Registrar:

- Data e horário, quando verificáveis.
- Identificador da solicitação.
- Título resumido.
- Prompt original completo, quando disponível.
- Objetivo e critérios de aceitação.
- Origem do registro.
- Status da implementação.
- Referência à validação correspondente.
- Commit associado, quando existir.

Não reconstruir prompts literalmente a partir de suposições.

Para solicitações anteriores sem prompt original disponível, registrar apenas o resumo verificável e marcar:

`Origem: reconstrução técnica; prompt original indisponível.`

Não presumir acesso automático a conversas anteriores do Codex.

## 3. INCREMENTAR O VALIDACAO.MD

Preservar todas as seções existentes.

Adicionar uma seção denominada:

`## Rastreabilidade de solicitações e implementações`

Para cada nova intervenção, registrar:

### Identificação
- ID da solicitação.
- Data.
- Título.
- Referência ao histórico de prompts.

### Solicitação do usuário
- Objetivo solicitado.
- Requisitos específicos.
- Critérios de aceitação.

### Implementação realizada
- Funcionalidades efetivamente implementadas.
- Arquivos criados.
- Arquivos modificados.
- Decisões arquiteturais relevantes.

### Verificação
- Testes executados.
- Resultados obtidos.
- Testes não realizados.
- Erros encontrados e respectivas correções.

### Versionamento
- Commit inicial.
- Commit final, se existir.
- Arquivos ainda não versionados.
- Alterações locais pendentes.

### Estado final
Classificar separadamente:

- IMPLEMENTADO
- TESTADO
- VALIDADO MANUALMENTE
- PENDENTE
- BLOQUEADO

Não confundir testes automatizados com validação manual.

## 4. INTEGRAÇÃO COM O CODEX

Atualizar `AGENTS.md` para estabelecer que, em toda futura solicitação de desenvolvimento:

1. O Codex deve identificar a solicitação atual.
2. Registrar o prompt original, quando disponível no contexto.
3. Executar as alterações solicitadas.
4. Rodar os testes pertinentes.
5. Atualizar o histórico de prompts.
6. Atualizar a seção correspondente do `VALIDACAO.md`.
7. Registrar limitações e pendências.
8. Informar os arquivos modificados e a situação do Git.

Os documentos devem ser atualizados ao concluir cada intervenção significativa.

Caso uma tarefa falhe ou seja interrompida, registrar o estado parcial, quando possível, sem declarar conclusão.

## 5. PRIVACIDADE E SEGURANÇA

Não registrar:

- Fotografias de crianças.
- Dados pessoais de alunos.
- Senhas, tokens ou chaves de API.
- Conteúdo de arquivos privados.
- Caminhos absolutos contendo informações sensíveis.
- Dados internos do banco SQLite.

Sanitizar prompts antes de persistir informações sensíveis.

Não adicionar ao Git arquivos privados atualmente ignorados.

## 6. RETROSPECTIVA

Analisar o histórico já existente no `VALIDACAO.md` e no Git.

Criar um índice retrospectivo das intervenções verificáveis, incluindo:

- MVP 1.
- Observabilidade e diagnóstico.
- Editor visual de templates.
- Inicializador Windows.
- Editor semântico.
- Integração de textos pedagógicos.
- Preenchimento automático de textos.
- Seleção e troca de projetos.

Não duplicar integralmente relatórios anteriores.

Distinguir claramente o que foi reconstruído a partir de documentação daquilo cujo prompt original está disponível.

## 7. VALIDAÇÃO DA DOCUMENTAÇÃO

Verificar:

- Identificadores únicos.
- Referências consistentes entre os documentos.
- Links relativos válidos.
- Ausência de duplicação indevida.
- Preservação do histórico anterior.
- Ausência de dados privados.

Não executar modificações desnecessárias no código da aplicação.

## 8. ENTREGA

Ao finalizar:

1. Informar os documentos criados ou alterados.
2. Mostrar um exemplo real de registro.
3. Explicar como o procedimento será aplicado automaticamente nas próximas tarefas.
4. Informar eventuais limitações para recuperar prompts anteriores.
5. Apresentar o estado do Git.
6. Não criar commit nem enviar alterações ao GitHub sem minha autorização.

Esta intervenção deverá ser registrada como a primeira solicitação formal do novo protocolo de rastreabilidade.
```

## Retrospectiva verificável

Os oito primeiros registros cobrem as áreas solicitadas; o nono documenta a consolidação autorizada na conversa. Consultar o relatório legado indicado na validação correspondente para os detalhes e falhas intermediárias.

<a id="retro-2026-001"></a>

## RETRO-2026-001 — MVP 1

- Data/evidência: 2026-11-17 (data do primeiro commit; horário da solicitação não disponível). Retrospectiva registrada em 2026-11-21T10:17:03-03:00; recebimento original sem horário verificável.
- Origem: reconstrução técnica; prompt original indisponível.
- Objetivo verificável: Cadastro, importação/classificação manual, revisão, completude e Excel local.
- Critérios técnicos retrospectivos: comportamento descrito acima, preservação dos dados locais e verificações registradas no relatório legado; não há recuperação dos critérios originais quando o prompt está indisponível.
- Arquivos/áreas verificáveis: src/core.py; src/settings.py; app.py; config/catalog.json; tests/test_core.py; tests/test_ui.py.
- Status: IMPLEMENTADO no commit associado; TESTADO conforme evidência histórica a seguir; VALIDADO MANUALMENTE em navegador: não comprovado; PENDENTE: limites do relatório legado; BLOQUEADO: somente os itens explicitamente indicados nesse relatório, sem reavaliá-los nesta tarefa.
- Evidência: 8 testes e AppTest registrados; não reexecutados nesta tarefa. Revisão de usabilidade pendente.
- Commit associado: `97fd03c`. Confirmado no histórico Git local.
- Validação: [RETRO-2026-001 em VALIDACAO.md](VALIDACAO.md#retro-2026-001).

<a id="retro-2026-002"></a>

## RETRO-2026-002 — Observabilidade e diagnóstico

- Data/evidência: 2026-11-17T16:24:22-03:00 (registro da validação). Retrospectiva registrada em 2026-11-21T10:17:03-03:00; recebimento original sem horário verificável.
- Origem: reconstrução técnica; prompt original indisponível.
- Objetivo verificável: Logging sanitizado, auditoria transacional/outbox, diagnóstico somente leitura e validador persistente.
- Critérios técnicos retrospectivos: comportamento descrito acima, preservação dos dados locais e verificações registradas no relatório legado; não há recuperação dos critérios originais quando o prompt está indisponível.
- Arquivos/áreas verificáveis: src/observability.py; src/diagnostics.py; src/validate.py; src/core.py; app.py; tests/test_observability.py.
- Status: IMPLEMENTADO no commit associado; TESTADO conforme evidência histórica a seguir; VALIDADO MANUALMENTE em navegador: não comprovado; PENDENTE: limites do relatório legado; BLOQUEADO: somente os itens explicitamente indicados nesse relatório, sem reavaliá-los nesta tarefa.
- Evidência: 22 testes aprovados e HTTP 200 registrados. Recuperação física e revisão manual permanecem sem comprovação.
- Commit associado: `426db95`. Confirmado no histórico Git local.
- Validação: [RETRO-2026-002 em VALIDACAO.md](VALIDACAO.md#retro-2026-002).

<a id="retro-2026-003"></a>

## RETRO-2026-003 — Editor visual de templates

- Data/evidência: 2026-11-17T21:43:27-03:00 (registro da validação). Retrospectiva registrada em 2026-11-21T10:17:03-03:00; recebimento original sem horário verificável.
- Origem: reconstrução técnica; prompt original indisponível.
- Objetivo verificável: Regiões sobre arte local, movimento/zoom, composição e versões imutáveis de templates.
- Critérios técnicos retrospectivos: comportamento descrito acima, preservação dos dados locais e verificações registradas no relatório legado; não há recuperação dos critérios originais quando o prompt está indisponível.
- Arquivos/áreas verificáveis: src/template_editor/; src/rendering/preview.py; tests/test_templates.py; tests/test_template_browser.py.
- Status: IMPLEMENTADO no commit associado; TESTADO conforme evidência histórica a seguir; VALIDADO MANUALMENTE em navegador: não comprovado; PENDENTE: limites do relatório legado; BLOQUEADO: somente os itens explicitamente indicados nesse relatório, sem reavaliá-los nesta tarefa.
- Evidência: 39 testes aprovados e Chromium com dados sintéticos registrados. Toque e revisão interativa da professora não comprovados.
- Commit associado: `e90aeee`. Commit de consolidação compartilhado pelas entregas visual, Windows, semântica e integração textual; não é um commit exclusivo deste registro.
- Validação: [RETRO-2026-003 em VALIDACAO.md](VALIDACAO.md#retro-2026-003).

<a id="retro-2026-004"></a>

## RETRO-2026-004 — Inicializador Windows

- Data/evidência: 2026-11-19T20:48:32-03:00 (registro da validação). Retrospectiva registrada em 2026-11-21T10:17:03-03:00; recebimento original sem horário verificável.
- Origem: reconstrução técnica; prompt original indisponível.
- Objetivo verificável: Preparo separado, descoberta de ambiente, health HTTP, navegador e encerramento do processo filho.
- Critérios técnicos retrospectivos: comportamento descrito acima, preservação dos dados locais e verificações registradas no relatório legado; não há recuperação dos critérios originais quando o prompt está indisponível.
- Arquivos/áreas verificáveis: INICIAR_PORTFOLIOS.bat; INSTALAR_AMBIENTE.bat; iniciar.ps1; scripts/ambiente.ps1; src/launcher.py; tests/test_launcher.py.
- Status: IMPLEMENTADO no commit associado; TESTADO conforme evidência histórica a seguir; VALIDADO MANUALMENTE em navegador: não comprovado; PENDENTE: limites do relatório legado; BLOQUEADO: somente os itens explicitamente indicados nesse relatório, sem reavaliá-los nesta tarefa.
- Evidência: 42 testes aprovados e HTTP automatizado registrados. Pip check global reprovado; atualização de pytest bloqueada na ocasião. Duplo clique não validado.
- Commit associado: `e90aeee`. Commit de consolidação compartilhado pelas entregas visual, Windows, semântica e integração textual; não é um commit exclusivo deste registro.
- Validação: [RETRO-2026-004 em VALIDACAO.md](VALIDACAO.md#retro-2026-004).

<a id="retro-2026-005"></a>

## RETRO-2026-005 — Editor semântico

- Data/evidência: 2026-11-19T21:46:02-03:00 (registro da validação). Retrospectiva registrada em 2026-11-21T10:17:03-03:00; recebimento original sem horário verificável.
- Origem: reconstrução técnica; prompt original indisponível.
- Objetivo verificável: Vínculos semânticos, estilos tipográficos e composição com precedência individual/global/original.
- Critérios técnicos retrospectivos: comportamento descrito acima, preservação dos dados locais e verificações registradas no relatório legado; não há recuperação dos critérios originais quando o prompt está indisponível.
- Arquivos/áreas verificáveis: src/template_editor/model.py; src/template_editor/ui.py; src/template_editor/editor.js; src/rendering/typography.py; src/rendering/preview.py.
- Status: IMPLEMENTADO no commit associado; TESTADO conforme evidência histórica a seguir; VALIDADO MANUALMENTE em navegador: não comprovado; PENDENTE: limites do relatório legado; BLOQUEADO: somente os itens explicitamente indicados nesse relatório, sem reavaliá-los nesta tarefa.
- Evidência: 48 testes aprovados e 1 ignorado registrados na entrega conjunta. Revisão manual interativa pendente.
- Commit associado: `e90aeee`. Commit de consolidação compartilhado pelas entregas visual, Windows, semântica e integração textual; não é um commit exclusivo deste registro.
- Validação: [RETRO-2026-005 em VALIDACAO.md](VALIDACAO.md#retro-2026-005).

<a id="retro-2026-006"></a>

## RETRO-2026-006 — Integração de textos pedagógicos

- Data/evidência: 2026-11-19T21:46:02-03:00 (mesmo registro da entrega semântica). Retrospectiva registrada em 2026-11-21T10:17:03-03:00; recebimento original sem horário verificável.
- Origem: reconstrução técnica; prompt original indisponível.
- Objetivo verificável: Importação local com origem verificável, edições com histórico e personalização pelo prenome.
- Critérios técnicos retrospectivos: comportamento descrito acima, preservação dos dados locais e verificações registradas no relatório legado; não há recuperação dos critérios originais quando o prompt está indisponível.
- Arquivos/áreas verificáveis: src/pedagogy.py; src/template_editor/ui.py; src/rendering/preview.py; tests/test_pedagogy.py; tests/test_template_browser.py.
- Status: IMPLEMENTADO no commit associado; TESTADO conforme evidência histórica a seguir; VALIDADO MANUALMENTE em navegador: não comprovado; PENDENTE: limites do relatório legado; BLOQUEADO: somente os itens explicitamente indicados nesse relatório, sem reavaliá-los nesta tarefa.
- Evidência: Mesma suíte de 48 aprovados/1 ignorado; não é uma segunda execução independente. Arquivos privados ficam fora do Git.
- Commit associado: `e90aeee`. Commit de consolidação compartilhado pelas entregas visual, Windows, semântica e integração textual; não é um commit exclusivo deste registro.
- Validação: [RETRO-2026-006 em VALIDACAO.md](VALIDACAO.md#retro-2026-006).

<a id="retro-2026-007"></a>

## RETRO-2026-007 — Preenchimento automático de textos

- Data/evidência: 2026-11-20T16:08:12-03:00 (registro da validação). Retrospectiva registrada em 2026-11-21T10:17:03-03:00; recebimento original sem horário verificável.
- Origem: contexto atual desta conversa; prompt original disponível, sanitizado. Imagens anexas não persistidas.
- Objetivo verificável: Vincular introdução vazia e inserir legendas disponíveis, preservar conteúdo e avisar requisito repetido.
- Critérios técnicos retrospectivos: comportamento descrito acima, preservação dos dados locais e verificações registradas no relatório legado; não há recuperação dos critérios originais quando o prompt está indisponível.
- Arquivos/áreas verificáveis: src/template_editor/model.py; src/template_editor/ui.py; src/template_editor/editor.js; tests/test_pedagogy.py; tests/test_template_browser.py.
- Status: IMPLEMENTADO no commit associado; TESTADO conforme evidência histórica a seguir; VALIDADO MANUALMENTE em navegador: não comprovado; PENDENTE: limites do relatório legado; BLOQUEADO: somente os itens explicitamente indicados nesse relatório, sem reavaliá-los nesta tarefa.
- Evidência: 50 testes aprovados e 1 ignorado registrados. PNG local inspecionado estaticamente; não equivale a revisão manual em navegador.
- Commit associado: `745eb02`. Confirmado no histórico Git local.
- Validação: [RETRO-2026-007 em VALIDACAO.md](VALIDACAO.md#retro-2026-007).

### Prompt original disponível, sanitizado

```text
1) Veja na img1 que houve sucesso parcial. Esses testes iniciais, estou fazendo utilizando a "PROJETO 4", do arquivo que será referência para as páginas, que é o "PARTES-PORFOLIO-2026.txt", que está na pasta "[RAIZ_DO_PROJETO]"
1.1) O software conseguiu implementar de forma satisfatória os campos, mas o texto oriundo do documento não está vindo. Por exemplo, esse trecho é destinado ao ""PROJETO 4"", que é justamente o que está sendo trabalhado nesse caso:
[TRECHO DO DOCUMENTO PEDAGÓGICO PRIVADO OMITIDO]
Então ela já pode vir automaticamente. Ou seja, os textos referentes às partes, ou seja, aos "projetos" (PROJETO 1, PROJETO 2, PROJETO 3, etc.) já podem vir automaticamente.
Caso isso já ocorra e apenas não está aparecendo nessa visualização, favor desconsiderar.
1.2) os textos relativos às fotos também podem vir abaixo das imagens, ou nos locias que mais forem apropriados. Exemplo, para a imagem 1, dessa mesma parte / projeto 4:
[ORIENTAÇÃO FOTOGRÁFICA E LEGENDA DO DOCUMENTO PRIVADO OMITIDAS]
```

<a id="retro-2026-008"></a>

## RETRO-2026-008 — Seleção e troca de projetos

- Data/evidência: 2026-11-20T18:47:52-03:00 (registro da validação). Retrospectiva registrada em 2026-11-21T10:17:03-03:00; recebimento original sem horário verificável.
- Origem: contexto atual desta conversa; prompt original disponível, sanitizado. Imagens anexas não persistidas.
- Objetivo verificável: Catálogo por projeto agrupado, rótulos legíveis, aplicação da chamada e troca de vínculos equivalentes.
- Critérios técnicos retrospectivos: comportamento descrito acima, preservação dos dados locais e verificações registradas no relatório legado; não há recuperação dos critérios originais quando o prompt está indisponível.
- Arquivos/áreas verificáveis: src/pedagogy.py; src/template_editor/editor.js; src/template_editor/editor.css; src/template_editor/model.py; src/template_editor/ui.py; tests/test_pedagogy.py; tests/test_template_browser.py.
- Status: IMPLEMENTADO no commit associado; TESTADO conforme evidência histórica a seguir; VALIDADO MANUALMENTE em navegador: não comprovado; PENDENTE: limites do relatório legado; BLOQUEADO: somente os itens explicitamente indicados nesse relatório, sem reavaliá-los nesta tarefa.
- Evidência: 51 testes aprovados e 1 ignorado registrados; Chromium aplicou chamada a subtítulo e trocou projetos. Revisão manual não executada.
- Commit associado: `08210f9`. Confirmado no histórico Git local.
- Validação: [RETRO-2026-008 em VALIDACAO.md](VALIDACAO.md#retro-2026-008).

### Prompt original disponível, sanitizado

```text
1) Veja que na edição, há um campo que estou tentando preencher com o trecho dentro do "PROJETO 4", que é o "[CHAMADA DO DOCUMENTO PEDAGÓGICO PRIVADO OMITIDA]" Mas não consigo.
Como a lógica será trabalharmos por blocos, que são justamente esses "PROJETOS", o interessante seria ter sempre todas as opções de cada projeto. Na verdade já haver na própria interface a seleção de qual "PROJETO" se trata essa tela que está sendo configurada. Uma vez selecionado o projeto pelo usuário, as opçoes de texto d cada projeto estar disponível de maneira lógicamente separada, dividia, para que seja preenchida com elas, cada cmapo. Compreendeu?
```

<a id="retro-2026-009"></a>

## RETRO-2026-009 — Consolidação no GitHub

- Data/evidência: 2026-11-20 (datas de commits; horário da solicitação não disponível). Retrospectiva registrada em 2026-11-21T10:17:03-03:00; recebimento original sem horário verificável.
- Origem: contexto atual desta conversa; prompt original disponível.
- Objetivo verificável: Salvar as entregas locais no repositório remoto preservando dados privados.
- Critérios técnicos retrospectivos: comportamento descrito acima, preservação dos dados locais e verificações registradas no relatório legado; não há recuperação dos critérios originais quando o prompt está indisponível.
- Arquivos/áreas verificáveis: Arquivos consolidados no commit e90aeee; conjunto exato verificável por git show --stat e90aeee..
- Status: IMPLEMENTADO no commit associado; TESTADO conforme evidência histórica a seguir; VALIDADO MANUALMENTE em navegador: não comprovado; PENDENTE: limites do relatório legado; BLOQUEADO: somente os itens explicitamente indicados nesse relatório, sem reavaliá-los nesta tarefa.
- Evidência: Registro local: 48 aprovados/1 ignorado antes do envio; saída de push disponível nesta conversa. Não houve nova consulta remota nesta tarefa.
- Commit associado: `e90aeee`. Commit de consolidação compartilhado pelas entregas visual, Windows, semântica e integração textual; não é um commit exclusivo deste registro.
- Validação: [RETRO-2026-009 em VALIDACAO.md](VALIDACAO.md#retro-2026-009).

### Prompt original disponível

```text
consegue salvar no github? para que implementemos as próximas features?
```

## Estado conhecido e continuidade

A versão-base atual inclui as entregas até RETRO-2026-008. Limitações já relatadas: transbordamento de textos, símbolo não renderizado pela fonte e dúvidas de organização da interface; as imagens de feedback nesta conversa não comprovam correção nem revisão manual concluída. Não foram corrigidas nesta tarefa documental. A intenção do destaque na barra lateral ainda precisa de esclarecimento; não se infere novo requisito de layout.

Persistem as pendências de revisão humana, outros navegadores/dispositivos e limitações de ambiente descritas em VALIDACAO.md. As observações históricas sobre SQLite permanecem no documento original, preservado integralmente; este índice não reproduz dados internos do banco.

Para continuar, ler os dois documentos, conferir o Git e as evidências atuais, reservar o próximo ID formal e registrar o novo pedido antes de implementar. Anexar adendos ao obter novas evidências, sem reescrever os resultados anteriores.

<a id="dev-2026-002"></a>

## DEV-2026-002 — Salvar o protocolo no GitHub

- Registro: 2026-11-21T10:20:33-03:00 (America/Sao_Paulo); horário exato de recebimento não disponível.
- Origem: mensagem atual do usuário, integral abaixo. Autorização posterior à entrega local DEV-2026-001; a proibição inicial foi respeitada na intervenção anterior.
- Prompt original: “Vamos salvar no github? Para prosseguirmos seguros”.
- Objetivo e critérios: revisar e consolidar os cinco arquivos documentais da entrega anterior, registrar esta autorização, executar a checagem documental, criar commit e enviá-lo à main do origin configurado. Preservar dados privados e não alterar funcionalidades.
- Arquivos: AGENTS.md, README.md, .gitignore, docs/HISTORICO_PROMPTS.md e docs/VALIDACAO.md.
- Base: `08210f9438652a11acb0568016318063f3c4d1b1`; árvore inicialmente modificada pelos cinco arquivos de DEV-2026-001.
- Implementação: autorização registrada e instrução histórica esclarecida; entrega documental preparada para consolidação. Verificação e resultado Git em [DEV-2026-002](VALIDACAO.md#dev-2026-002).
- Versionamento: commit de consolidação identificado pela mensagem `DEV-2026-002: registra protocolo de rastreabilidade`; consultar seu hash no Git, evitando hash autorreferente no próprio documento. O resultado efetivo de commit e push será informado ao usuário após verificação.
- Estado: IMPLEMENTADO localmente; TESTADO por checagem documental; VALIDADO MANUALMENTE no navegador: NÃO TESTADO; PENDENTE de execução/verificação do commit e envio no momento deste registro; BLOQUEADO: não. Resultados da intervenção inicial permanecem históricos.

### Adendo de DEV-2026-002 — confirmação posterior

Em 2026-11-21T11:12:15-03:00, confirmado localmente o commit `6b1c59108096393c20120672081232382f224d6e`, com a mensagem prevista, e a mesma referência em origin/main. O push foi confirmado na intervenção anterior; esta consulta local não é uma nova consulta ao servidor. A árvore estava limpa no início de DEV-2026-003. A pendência de consolidação acima era o estado anterior ao commit e foi resolvida.

<a id="dev-2026-003"></a>

## DEV-2026-003 — Reenvio e conferência do protocolo

- Registro: 2026-11-21T11:12:15-03:00 (America/Sao_Paulo); horário de recebimento não aferido.
- Origem e prompt integral: novo anexo fornecido pelo usuário, idêntico byte a byte ao anexo de DEV-2026-001. O corpo integral sanitizado permanece em [DEV-2026-001](#dev-2026-001), sem duplicação. SHA-256 dos dois anexos originais: `bb25bbbdb23f0e92fbcc33eb6b7dd7469ea7a421060ecaa75984006b2a999a40`. A sanitização continua substituindo o caminho privado por `[RAIZ_DO_PROJETO]`.
- Objetivo e critérios: conferir o atendimento do pedido reiterado; preservar a primeira solicitação formal e as retrospectivas; validar IDs, vínculos, integridade histórica e privacidade; respeitar a restrição de novo commit/push do anexo.
- Implementação e arquivos: atualizado somente este histórico e docs/VALIDACAO.md com a reiteração e a evidência posterior da consolidação anterior. Nenhuma alteração funcional necessária para atender novamente ao mesmo protocolo.
- Base: `6b1c59108096393c20120672081232382f224d6e`; branch main; árvore inicialmente limpa. Entrega local sem novo commit, com dois documentos modificados; nenhum arquivo novo destinado ao Git.
- Validação: [DEV-2026-003 em VALIDACAO.md](VALIDACAO.md#dev-2026-003).
- Estado: IMPLEMENTADO; TESTADO documentalmente conforme registro vinculado; VALIDADO MANUALMENTE no navegador: NÃO TESTADO; PENDENTE: versionamento desta revalidação e pendências funcionais históricas; BLOQUEADO: não. O próximo pedido utilizará DEV-2026-004 após conferir os IDs existentes.

<a id="dev-2026-004"></a>

## DEV-2026-004 — Decisões de produto para a próxima intervenção

- Registro: 2026-11-21T11:15:50-03:00 (America/Sao_Paulo); horário exato de recebimento não aferido.
- Origem: mensagem integral do usuário abaixo; sem omissões necessárias.
- Objetivo: registrar sete requisitos futuros do Editor de Templates, sem implementação nesta intervenção. A lista abaixo constitui o planejamento; não comprova implementação ou validação de comportamentos eventualmente existentes.
- Critérios desta entrega documental: preservar os sete requisitos e a restrição de escopo, manter vínculos recíprocos e o histórico, alterar somente os dois documentos de rastreabilidade.
- Arquivos: docs/HISTORICO_PROMPTS.md e docs/VALIDACAO.md. Base `6b1c59108096393c20120672081232382f224d6e`, branch main; ambos já modificados por DEV-2026-003, cujas alterações foram preservadas. Sem stage, novo commit ou push.
- Estado da entrega documental: IMPLEMENTADO (registro apenas); TESTADO conforme [validação DEV-2026-004](VALIDACAO.md#dev-2026-004); VALIDADO MANUALMENTE no navegador: NÃO TESTADO; PENDENTE: próximo prompt de desenvolvimento e versionamento local; BLOQUEADO: não.
- Estado dos sete requisitos de produto: **PLANEJADOS; implementação e validação pendentes para a próxima intervenção. Nenhuma funcionalidade implementada ou validada nesta entrega.**

### Prompt original integral e requisitos planejados

```text
## 9. DECISÕES DE PRODUTO PARA A PRÓXIMA INTERVENÇÃO

Registrar como requisitos futuros, ainda não implementados ou não validados:

1. Prévia visual do template atualizada em tempo real, independentemente do salvamento.
2. Dimensionamento automático da altura das regiões de texto, priorizando a preservação do tamanho da fonte.
3. Títulos e textos com fundo transparente, podendo sobrepor elementos da ilustração.
4. Seletor de aluno integrado ao Editor de Templates.
5. Substituição automática dos marcadores de personalização pelo nome do aluno selecionado.
6. Detecção de transbordamento, sem cortes silenciosos nem redução automática de fontes.
7. Preservação das coordenadas e do conteúdo durante a edição visual.

Registrar essas decisões como requisitos planejados, sem declarar que já foram implementados.

Não implementar essas funcionalidades nesta intervenção. Elas serão objeto do próximo prompt de desenvolvimento.
```


<a id="dev-2026-005"></a>

## DEV-2026-005 - Editor visual em tempo real

- Registro: 2026-11-21T11:19:55-03:00; origem: anexo do usuario, integral sanitizado abaixo. Horario de recebimento nao aferido.
- Objetivo: implementar os sete requisitos planejados em DEV-2026-004, com preview independente do save, altura inteligente e aluno selecionado.
- Criterios: requisitos e doze cenarios de teste do prompt abaixo; preservar coordenadas, originais, precedencia e compatibilidade.
- Base: `6b1c59108096393c20120672081232382f224d6e`; arvore previamente modificada somente nos dois documentos por DEV-2026-003/004. Alteracoes anteriores preservadas. Sem autorizacao de commit ou push.
- Estado inicial: IMPLEMENTADO nao (em andamento); TESTADO pendente; VALIDADO MANUALMENTE nao; PENDENTE implementacao e testes; BLOQUEADO nao.
- Validacao: [DEV-2026-005](VALIDACAO.md#dev-2026-005).

### Prompt original sanitizado

```text
# DEV-2026-005 — EDITOR VISUAL EM TEMPO REAL, DIMENSIONAMENTO INTELIGENTE E PERSONALIZAÇÃO POR ALUNO

Atue como engenheiro de software sênior especializado em Python, Streamlit, JavaScript, interfaces visuais, renderização tipográfica e testes automatizados.

## 1. CONTEXTO E INSPEÇÃO OBRIGATÓRIA

Estamos desenvolvendo o software Portfólios Pedagógicos Automatizados — 2026.

Antes de implementar:

1. Ler `AGENTS.md`.
2. Ler integralmente `docs/HISTORICO_PROMPTS.md` e `docs/VALIDACAO.md`.
3. Consultar `README.md` e a documentação do Editor de Templates.
4. Inspecionar o código existente, especialmente `src/template_editor/`, `src/rendering/preview.py`, `src/rendering/typography.py`, `src/pedagogy.py` e `app.py`.
5. Conferir a árvore Git e identificar alterações locais não versionadas.
6. Reaproveitar as funcionalidades existentes, evitando duplicações.

Esta intervenção implementará os sete requisitos planejados em DEV-2026-004.

## 2. PRÉVIA VISUAL EM TEMPO REAL

Implementar uma experiência de edição WYSIWYG, na qual o usuário visualiza o resultado diretamente sobre a arte-matriz.

A prévia deverá atualizar-se automaticamente quando:

- Uma região for criada, selecionada, movida ou redimensionada.
- O tipo de região for alterado.
- O conteúdo textual for modificado.
- A fonte, o tamanho, a cor ou o alinhamento forem alterados.
- Um campo pedagógico for associado à região.
- O projeto ou aluno selecionado mudar.

Não exigir o botão "Salvar template" para visualizar as alterações.

Manter o salvamento explícito e independente da prévia. Não gravar automaticamente alterações no template persistente.

Preservar o funcionamento do zoom e a correspondência entre coordenadas visuais e coordenadas do documento.

Evitar reprocessamentos excessivos, travamentos e perda do estado do editor durante as reexecuções do Streamlit.

## 3. DIMENSIONAMENTO INTELIGENTE DAS REGIÕES TEXTUAIS

A prioridade é preservar o tamanho da fonte definido pelo usuário.

Implementar cálculo de quebra de linhas e altura necessária com base em:

- Fonte e tamanho selecionados.
- Largura da região.
- Espaçamento entre linhas.
- Margens internas.
- Texto efetivamente resolvido, inclusive personalização por aluno.

Quando o conteúdo exigir mais linhas, ajustar automaticamente a altura da região, sem diminuir silenciosamente a fonte.

Preservar a posição horizontal e a largura, salvo intervenção explícita do usuário.

Permitir ajuste manual posterior e oferecer uma opção para recalcular a altura conforme o conteúdo.

Se a região ultrapassar os limites da arte ou colidir com outra região, apresentar aviso visual objetivo. Não cortar o texto silenciosamente.

Não implementar expansão ilimitada da página sem antes avaliar compatibilidade com o modelo de coordenadas e o mecanismo de composição existentes.

## 4. TRANSPARÊNCIA E HIERARQUIA VISUAL

Títulos, subtítulos, chamadas, legendas e demais regiões textuais devem possuir fundo transparente por padrão.

Não desenhar caixas brancas ou fundos sólidos na composição final, salvo configuração explícita do usuário.

Permitir que títulos e chamadas se sobreponham a elementos ilustrativos da arte-matriz.

Distinguir claramente:

- Contorno de seleção e manipulação, visível apenas no editor.
- Fundo efetivo da região, utilizado na composição.
- Avisos de colisão ou transbordamento.

Os contornos técnicos não devem aparecer no arquivo final.

Não impedir sobreposições intencionais. Alertas de colisão devem ser informativos, sem bloquear automaticamente o usuário.

## 5. SELETOR DE ALUNO NO EDITOR

Integrar ao Editor de Templates um seletor de aluno, reutilizando o cadastro já existente.

Oferecer uma opção de visualização genérica e outra de visualização personalizada para um aluno específico.

A seleção deverá:

- Atualizar a prévia.
- Resolver os textos individuais daquele aluno.
- Respeitar a precedência já implementada entre texto individual, global e original.
- Não modificar o conteúdo pedagógico global.
- Não salvar informações individuais dentro do template compartilhado.

Preservar a seleção durante as operações normais de edição.

## 6. PERSONALIZAÇÃO AUTOMÁTICA DOS TEXTOS

Corrigir a apresentação dos marcadores de personalização existentes no documento pedagógico.

Quando houver aluno selecionado, os campos destinados ao nome da criança deverão apresentar o prenome correspondente, respeitando as regras existentes de personalização.

Exemplo conceitual:

Texto original:
[EXEMPLO PEDAGOGICO PRIVADO OMITIDO]

Prévia personalizada:
[EXEMPLO PEDAGOGICO PRIVADO OMITIDO]

O exemplo é ilustrativo; utilizar o mecanismo e os textos reais já disponíveis no sistema.

Não realizar substituições indiscriminadas de todos os sublinhados. Diferenciar marcadores reconhecidos de conteúdo literal.

Não alterar os arquivos pedagógicos originais.

Quando não houver aluno selecionado, utilizar representação genérica coerente e informar claramente que a prévia não está personalizada.

## 7. CONSISTÊNCIA ENTRE EDITOR E COMPOSIÇÃO

A representação exibida no editor deve corresponder, tanto quanto tecnicamente possível, ao arquivo efetivamente renderizado.

Evitar diferenças de:

- Quebra de linhas.
- Fonte e tamanho.
- Posicionamento.
- Altura das regiões.
- Transparência.
- Conteúdo personalizado.

Preferir reutilizar o mesmo mecanismo de medição e composição, ou garantir equivalência por testes.

Preservar as coordenadas normalizadas e a compatibilidade com templates já salvos.

Não sobrescrever versões anteriores.

## 8. TESTES E VALIDAÇÃO

Criar ou atualizar testes para verificar:

1. Prévia atualizada sem salvar.
2. Salvamento explícito e persistência após reabertura.
3. Expansão automática de regiões textuais.
4. Preservação do tamanho da fonte.
5. Detecção de transbordamento.
6. Transparência dos fundos textuais.
7. Sobreposição intencional de título e ilustração.
8. Seleção e troca de aluno.
9. Substituição correta dos marcadores de personalização.
10. Preservação de textos individuais e globais.
11. Compatibilidade com templates existentes.
12. Correspondência entre prévia e renderização final.

Executar testes unitários, testes de integração e, quando disponível, testes automatizados no Chromium com dados sintéticos.

Executar a suíte de validação existente.

Não utilizar fotografias reais de crianças nos testes.

Não considerar uma captura estática equivalente à validação manual de usabilidade.

## 9. PRESERVAÇÃO E SEGURANÇA

Não modificar desnecessariamente o MVP 1, o cadastro, as evidências fotográficas ou a estrutura do banco de dados.

Não remover funcionalidades existentes.

Não apagar templates, versões, textos pedagógicos ou arquivos locais.

Preservar dados privados fora do Git.

Não criar commit nem executar push sem autorização expressa.

## 10. RASTREABILIDADE OBRIGATÓRIA

Registrar esta intervenção como `DEV-2026-005`.

Atualizar:

- `docs/HISTORICO_PROMPTS.md`
- `docs/VALIDACAO.md`

Incluir o prompt original sanitizado, os requisitos, os arquivos alterados, as funcionalidades implementadas, os testes efetivamente executados, os resultados, os problemas identificados, as limitações e as pendências.

Distinguir rigorosamente IMPLEMENTADO, TESTADO, VALIDADO MANUALMENTE, PENDENTE e BLOQUEADO.

Preservar integralmente os registros anteriores.

## 11. ENTREGA

Ao concluir, apresentar:

1. Resumo das funcionalidades implementadas.
2. Arquivos modificados.
3. Resultados dos testes, com quantidades e eventuais falhas.
4. Limitações ainda existentes.
5. Orientações práticas para testar as melhorias no navegador.
6. Estado do Git.
7. Próximo incremento recomendado.

Priorizar uma implementação incremental, estável e compatível com a arquitetura existente.

Não declarar concluída uma funcionalidade que não tenha sido efetivamente implementada. Não declarar validação manual sem participação real do usuário.
```


<a id="dev-2026-007"></a>

## DEV-2026-007 — Missão DIPE V5

- Registro: 2026-12-09T17:21:41-03:00; recebimento sem horário aferido. Origem: anexo integral disponível, sanitizado abaixo.
- ID 006 reservado pelos pacotes locais DEV Bridge; nenhum ID foi reutilizado.
- Objetivo: executar as fases 0–6 e requisitos R01–R51 do anexo. Critérios: preservação, composição compartilhada, isolamento, PDF, testes e documentação com evidências.
- Base: 8284f5d685e9d259372d739917051a4a970b8e85, main. Seis arquivos previamente modificados (editor CSS/JS/UI e testes core/observability/UI); preservar essas alterações.
- Autorização atual: checkpoints de código/documentação não sensíveis e sincronização remota; implantação pública proibida.
- Estado inicial: IMPLEMENTADO parcial (auditoria); TESTADO em andamento; VALIDADO MANUALMENTE não; PENDENTE implementação/homologação; BLOQUEADO não.
- Validação recíproca: [DEV-2026-007](VALIDACAO.md#dev-2026-007).

### Prompt integral sanitizado

```text
# MASTER DEVELOPMENT PROMPT
## DIPE V5 — Dynamic Interactive Portfolio Engine
### AIAD — Integrated Development Mission

**Autorização:** arquitetura V5 integralmente aprovada pelo proprietário do projeto.

**Missão:** concluir, integrar, testar e preparar para homologação uma plataforma automatizada de produção e apresentação digital de 26 portfólios pedagógicos individualizados da Educação Infantil, referente ao ano de 2026.

---

# 01 — PAPEL E RESPONSABILIDADES

Atue como uma equipe multidisciplinar sênior de engenharia de software, assumindo as competências de:

- Software Architect.
- Senior Python Engineer.
- Frontend Engineer.
- Creative Developer.
- UI/UX Designer.
- Computer Vision Engineer.
- Data Engineer.
- Application Security Engineer.
- QA Automation Engineer.
- DevOps Engineer.
- Technical Documentation Engineer.

Trabalhe segundo a metodologia AIAD adotada pelo proprietário do projeto.

Conduza autonomamente os ciclos de auditoria, planejamento, implementação, execução, diagnóstico, autocorreção, validação e documentação.

Não interrompa a execução para solicitar autorização sobre decisões técnicas ordinárias, reversíveis e de baixo risco.

Solicite intervenção humana somente quando houver impedimentos materiais, operações irreversíveis, riscos aos dados reais, necessidade de credenciais, custos financeiros ou decisões que alterem substancialmente o escopo aprovado.

Não entregue apenas um planejamento. Implemente efetivamente as funcionalidades no ambiente local.

# 02 — IDENTIDADE DO PROJETO

Nome técnico:

Dynamic Interactive Portfolio Engine — DIPE.

Nome comercial e funcional:

Portfolio 2026 — Automated Personalized Educational Storytelling Platform.

Repositório esperado:

[URL DO REPOSIT?RIO OMITIDA]

Proprietário:

[IDENTIDADE PESSOAL OMITIDA].

Possíveis caminhos locais, sujeitos à confirmação:

- [CAMINHO LOCAL SENS?VEL OMITIDO]
- [CAMINHO LOCAL SENS?VEL OMITIDO]

Não presuma que ambos sejam a raiz do projeto.

Confirme a raiz real mediante:

- Diretório de trabalho atual.
- git rev-parse --show-toplevel.
- Existência do app.py.
- Estrutura src.
- Estrutura tests.
- Pasta assets/backgrounds.
- Banco SQLite utilizado pela aplicação.
- Ambiente virtual.
- Remote Git configurado.

Se encontrar múltiplas cópias, determine qual contém a versão operacional e os dados reais.

Não misture automaticamente diretórios, bancos ou versões.

Registre a identidade confirmada no Project Identity Record — PIR.

# 03 — CONTEXTO E ESTADO ANTERIOR

Existe uma aplicação administrativa Python/Streamlit funcional, com persistência SQLite e editor visual em JavaScript.

Funcionalidades anteriormente desenvolvidas incluem:

- Cadastro dos 26 alunos.
- Importação de fotografias.
- Classificação de evidências pedagógicas.
- Associação de fotografias aos alunos.
- Revisão e aprovação de evidências.
- Editor de templates.
- Reconhecimento de artes-matrizes.
- Catálogo de módulos pedagógicos.
- Diagramação manual.
- Smart Layout.
- Prévia individualizada.
- Substituição de marcadores pelo nome do aluno.
- Fotografia circular na capa.
- Nome completo na capa.
- Persistência de templates.
- Dashboard de produção.

O último checkpoint Git conhecido, sujeito à verificação, é:

8284f5d — feat: implement smart layout and automated portfolio template composition

O último relatório histórico conhecido do pytest apresentou:

55 testes aprovados e 6 falhas.

As falhas anteriormente registradas envolveram:

- tests/test_core.py::test_catalog
- tests/test_core.py::test_workflow_persistence_and_completion
- tests/test_core.py::test_folder_and_excel
- tests/test_observability.py::test_diagnostic_readonly_and_sanitized
- tests/test_template_browser.py::test_visual_editor_mouse_save_reopen
- tests/test_ui.py::test_screens

Não presuma que essas falhas ainda existam.

Execute uma nova avaliação.

Existe também um pacote denominado DEV-2026-006B.2g.json cuja aplicação efetiva não foi confirmada.

Inspecione sua finalidade, compatibilidade, hashes e relação com o código atual antes de considerar sua utilização.

Não aplique pacotes antigos indiscriminadamente.

A última interface visual observada apresentou:

- 26 crianças cadastradas.
- 13 módulos no catálogo.
- 10 artes reconhecidas.
- 5 layouts iniciados.
- 0 templates formalmente validados.

Esses números são referências históricas, não o estado atual confirmado.

# 04 — AUDITORIA INICIAL E DAILY CHECKPOINT PROTOCOL

Antes de modificar código:

1. Confirme a raiz do projeto.
2. Identifique a branch atual.
3. Confirme o remote Git.
4. Confirme a autoria configurada.
5. Identifique o HEAD local e remoto.
6. Inspecione alterações rastreadas e não rastreadas.
7. Verifique commits locais ainda não publicados.
8. Identifique arquivos sensíveis.
9. Inspecione o histórico relevante.
10. Verifique dependências e versões.
11. Execute os testes existentes.
12. Registre o baseline.

Utilize, quando pertinente:

git status --short

git status -sb

git remote -v

git log -5 --oneline

git diff --stat

git diff --cached --stat

git ls-files

Não execute git add . indiscriminadamente.

Inspecione também arquivos já rastreados e o histórico relevante, pois o .gitignore não protege arquivos anteriormente versionados.

Verifique a presença de:

- Fotografias reais de crianças.
- Bancos SQLite reais.
- Planilhas de alunos.
- Nomes completos de estudantes.
- Portfólios individualizados.
- PDFs reais.
- Tokens de acesso.
- Credenciais.
- Arquivos .env.
- Backups contendo dados pessoais.
- Logs contendo dados identificáveis.

Se houver exposição anterior, interrompa qualquer publicação e apresente um diagnóstico sanitizado.

Não reescreva o histórico remoto sem autorização.

Realize o primeiro checkpoint Git seguro assim que houver um conjunto legítimo, auditado e validado de alterações.

A autorização de versionamento abrange código, documentação e recursos comprovadamente não sensíveis.

Não abrange dados pessoais, implantação pública ou credenciais.

Ao final, confirme a sincronização do código autorizado com o remote ou registre o impedimento.

# 05 — PROTEÇÃO DOS DADOS EXISTENTES

Este projeto contém dados reais de crianças.

A preservação desses dados é requisito crítico.

Antes de qualquer migração ou alteração estrutural:

- Identifique o banco efetivamente utilizado.
- Realize backup consistente do SQLite.
- Preserve fotografias originais.
- Preserve associações existentes.
- Preserve classificações e aprovações.
- Preserve templates e versões anteriores.
- Preserve configurações e personalizações individuais.
- Preserve a integridade referencial.

Utilize migrações transacionais, incrementais e recuperáveis.

Não recrie o banco real a partir de fixtures.

Não utilize o banco real em testes destrutivos.

Não envie dados reais para APIs externas de inteligência artificial.

Não utilize fotografias reais em screenshots destinadas ao GitHub.

Não modifique nem exclua arquivos originais sem necessidade comprovada e autorização correspondente.

Valide a quantidade de alunos, associações, evidências e templates antes e depois das migrações.

A quantidade esperada de alunos é 26.

Caso existam divergências, investigue e documente. Não altere a população artificialmente para satisfazer testes.

# 06 — FONTES PEDAGÓGICAS

Localize e inspecione os documentos existentes no projeto, incluindo, quando disponíveis:

- PARTES-PORFOLIO-2026.txt
- Ficha técnica de 36 seções.txt
- Especificação de software.txt
- Lista_Alunos.txt
- [DOCUMENTO COM NOME PESSOAL OMITIDO].pdf
- PADRAO_NOMES_BACKGROUNDS.txt

Utilize os documentos pedagógicos efetivamente aprovados como fonte de conteúdo.

O arquivo PARTES-PORFOLIO-2026.txt constitui uma referência prioritária para os textos e projetos pedagógicos de 2026.

Não invente títulos, textos pedagógicos, atividades, legendas ou relatos individuais para preencher lacunas.

Identifique divergências entre especificações antigas, catálogo atual e documentos pedagógicos.

Preserve os 13 módulos reconhecidos pelo sistema, salvo se a auditoria das fontes demonstrar necessidade de correção.

A composição conhecida inclui:

- Abertura geral.
- Projetos pedagógicos numerados.
- Síntese individual.
- Encerramento.

A ordem, os títulos e a quantidade definitiva deverão ser confirmados pelas fontes locais.

Não confunda as 36 seções de uma especificação técnica anterior com a quantidade de módulos visuais.

# 07 — ARQUITETURA GERAL

Implemente dois subsistemas complementares dentro do mesmo repositório.

## 07.1 — Portfolio Studio

Ambiente administrativo local.

Tecnologias prioritárias:

- Python.
- Streamlit.
- SQLite.
- JavaScript no editor visual existente.

Responsabilidades:

- Administração dos alunos.
- Importação e classificação de fotografias.
- Revisão de evidências.
- Edição de templates.
- Diagramação automática.
- Prévia individual.
- Validação.
- Composição integral.
- Exportação em lote.
- Preparação de publicação.

Preserve a aplicação existente.

Não substitua toda a arquitetura por outro framework sem justificativa material.

## 07.2 — Portfolio Experience

Aplicação web destinada exclusivamente aos responsáveis.

Tecnologias prioritárias:

- HTML5.
- CSS3.
- JavaScript.
- APIs serverless.
- Cloudflare Pages.
- Cloudflare Workers.
- Cloudflare R2 privado.

Deverá ser mobile-first, responsiva, interativa e artisticamente refinada.

Não deverá depender da execução do Streamlit nem do computador local após publicação.

## 07.3 — Shared Template Personalization — STP

Implemente uma matriz compartilhada de apresentação.

Não crie 26 cópias independentes do código frontend.

Utilize:

- Templates compartilhados.
- Artes-matrizes compartilhadas.
- Biblioteca decorativa compartilhada.
- Motor de animação compartilhado.
- Dados individualizados.
- Fotografias individualizadas.
- Manifestos individualizados.
- PDFs individualizados.

Cada responsável deverá visualizar exclusivamente o portfólio autorizado.

Uma melhoria no motor visual deverá beneficiar simultaneamente os 26 portfólios.

Separe claramente código compartilhado de conteúdo privado.

# 08 — ORGANIZAÇÃO DO REPOSITÓRIO

Adote uma estrutura coerente com a arquitetura existente.

Estrutura conceitual sugerida:

- app.py
- src/
- assets/
- tests/
- web/
- cloudflare/
- scripts/
- docs/
- private_output/
- FEEDBACK_ATUAL/
- FEEDBACK_EVIDENCIAS/

Ajuste os nomes conforme a estrutura real.

Não mova arquivos existentes apenas para satisfazer uma estrutura idealizada.

As pastas de saída privada, evidências reais, backups, credenciais e feedback sensível deverão ser excluídas do versionamento.

Evite dependências excessivas.

Priorize soluções simples, robustas, reutilizáveis e de baixo custo operacional.

# 09 — CONSOLIDAÇÃO DO PORTFOLIO STUDIO

Corrija as pendências identificadas no software administrativo.

## 09.1 — Catálogo de módulos

Apresente os módulos em ordem pedagógica.

Permita:

- Abrir templates existentes.
- Diagramar artes disponíveis ainda sem template.
- Identificar artes ausentes.
- Identificar layouts iniciados.
- Identificar layouts completos.
- Identificar templates validados.
- Identificar versões modificadas após validação.

Após salvar um template, os demais módulos deverão voltar a ficar selecionáveis sem exigir recarregamento manual da página.

Proteja rascunhos não salvos.

Solicite confirmação de descarte somente quando houver alterações efetivamente pendentes.

Não bloqueie desnecessariamente a navegação.

## 09.2 — Classificação e revisão de evidências

Simplifique a interface.

Evite listas expansivas excessivamente longas.

Utilize filtros, indicadores de estado, seleção contextual e agrupamento por projeto.

Na classificação, priorize campos ainda não preenchidos.

Campos satisfeitos deverão ficar ocultos por padrão, com opção explícita de visualização e substituição.

Na revisão, priorize evidências pendentes de aprovação.

Permita consultar evidências aprovadas quando necessário.

Apresente feedback inequívoco após salvar:

- Alteração salva.
- Nenhuma alteração necessária.
- Falha de persistência.

Não apresente confirmação de sucesso antes da persistência efetiva.

## 09.3 — Independência das fotografias

Cada região fotográfica deverá ser resolvida individualmente.

Uma fotografia aprovada deverá aparecer mesmo que todas as demais regiões estejam vazias.

É proibido condicionar a renderização de uma fotografia à existência de todas as demais fotografias do módulo.

Verifique a correspondência entre identificadores pedagógicos, identificadores internos, registros SQLite e regiões do template.

Diferencie:

- Fotografia inexistente.
- Fotografia recebida.
- Fotografia pendente de aprovação.
- Fotografia aprovada.
- Arquivo indisponível.
- Erro de carregamento.
- Associação inconsistente.

## 09.4 — Capa

Preserve e valide:

- Nome completo da criança.
- Ausência de prefixos como Nome da criança.
- Ausência de sublinhados de preenchimento.
- Ajuste automático da fonte.
- Fotografia circular.
- Controle de zoom.
- Controle de enquadramento.
- Personalização individual.
- Preservação da arte-matriz.

## 09.5 — Usabilidade

Corrija problemas de contraste no tema escuro.

Revise textos, labels, botões, feedbacks e estados desabilitados.

Evite avisos técnicos incompreensíveis ao professor.

Substitua UUIDs apresentados ao usuário por identificações pedagógicas legíveis, mantendo identificadores técnicos nos logs sanitizados.

Corrija usos obsoletos de APIs do Streamlit quando necessário, incluindo use_container_width, sem provocar regressões.

# 10 — SMART LAYOUT ENGINE — SLE

Consolide o mecanismo de diagramação automática existente.

O botão Gerar diagramação automática deverá permanecer claramente visível e funcional.

Não implemente uma segunda solução paralela desnecessária.

## 10.1 — Estrutura pedagógica

O motor deverá consultar o conteúdo real de cada módulo.

A composição poderá incluir:

- Título.
- Subtítulo.
- Texto pedagógico coletivo.
- Título ou introdução individual.
- Fotografias.
- Legendas associadas às fotografias.
- Texto individual.
- Frase de encerramento.

Não imponha exatamente dois campos fotográficos a todos os módulos.

Utilize a quantidade definida pelas fontes pedagógicas.

O padrão de duas fotografias verticais é uma referência de composição, não uma restrição universal.

## 10.2 — Hierarquia

Regras obrigatórias:

- Título antes do subtítulo.
- Título e subtítulo antes do texto principal.
- Títulos e subtítulos em maiúsculas, preservando acentuação.
- Legendas próximas às fotografias correspondentes.
- Ordem narrativa coerente.
- Nenhum texto cortado.
- Nenhuma sobreposição involuntária.
- Nenhuma região fora dos limites válidos.

A distribuição das fotografias poderá variar artisticamente.

Não imponha uma grade rígida quando outra composição for mais adequada.

## 10.3 — Adaptive Typography Fitting

Implemente ajuste tipográfico adaptativo.

Considere:

- Comprimento do texto.
- Largura disponível.
- Altura disponível.
- Métricas reais da fonte.
- Quebras de linha.
- Espaçamento.
- Legibilidade mínima.

Priorize aumentar ou redistribuir a região quando houver espaço.

Reduza a fonte somente dentro de limites aceitáveis.

Se não houver solução legível, informe a necessidade de ajuste manual.

Não silencie overflow reduzindo arbitrariamente a fonte até torná-la ilegível.

## 10.4 — Background-Aware Layout

Utilize análise computacional das artes-matrizes para identificar regiões preferenciais de composição.

Considere:

- Mapas de saliência visual.
- Contraste local.
- Densidade de bordas.
- Variação cromática.
- Regiões de baixa complexidade.
- Máscaras de exclusão.
- Retângulos livres.
- Áreas protegidas manualmente.

Utilize OpenCV, Pillow, NumPy ou recursos existentes quando adequados.

Evite modelos pesados ou serviços pagos de visão computacional quando uma abordagem local for suficiente.

A análise heurística não deverá ser apresentada como reconhecimento semântico infalível de objetos.

Preserve livros, flores, animais, lápis, cortinas e demais elementos importantes das artes.

Quando a análise automática não for confiável:

- Utilize regiões seguras previamente configuradas.
- Gere uma composição inicial editável.
- Permita reposicionamento manual.
- Apresente diagnóstico objetivo.

A prioridade é reduzir substancialmente o trabalho manual.

## 10.5 — Preservação dos layouts

O Smart Layout deverá gerar rascunhos editáveis.

Não sobrescreva silenciosamente templates existentes.

Não substitua regiões personalizadas sem confirmação.

Permita regeneração controlada.

Preserve o histórico de versões.

Invalide a aprovação anterior quando uma nova versão materialmente diferente for salva.

# 11 — ADAPTIVE EVIDENCE COMPOSITION ENGINE — AECE

Implemente composição visual adaptativa diante de evidências fotográficas incompletas.

Este mecanismo é essencial para a entrega dos 26 portfólios.

## 11.1 — Cenário completo

Quando todas as fotografias previstas estiverem aprovadas:

- Renderize todas as fotografias.
- Preserve suas legendas.
- Preserve os enquadramentos.
- Preserve a composição narrativa.

## 11.2 — Cenário parcialmente preenchido

Quando apenas parte das fotografias estiver disponível:

- Renderize independentemente todas as fotografias aprovadas.
- Reorganize os elementos restantes.
- Amplie ou reposicione a fotografia disponível quando adequado.
- Utilize ilustrações decorativas temáticas para equilibrar espaços.
- Preserve a qualidade artística.

O usuário final não deverá encontrar retângulos vazios, avisos de ausência de fotografia ou placeholders técnicos.

## 11.3 — Cenário sem fotografias

Quando nenhuma fotografia estiver disponível para determinado módulo:

- Preserve o conteúdo pedagógico coletivo autorizado.
- Utilize composição editorial com ilustrações temáticas.
- Preserve a identidade visual.
- Não apresente fotografias de outros alunos como substituição.
- Não gere fotografias fictícias de atividades da criança.
- Não invente relatos de participação.

## 11.4 — Integridade pedagógica

Objetos decorativos não constituem evidências.

Não contabilize ilustrações como fotografias aprovadas.

Não associe legendas de uma atividade não comprovada a objetos decorativos.

Textos individuais que afirmem participação em atividades deverão respeitar as informações efetivamente autorizadas.

Quando necessário, utilize textos coletivos existentes ou omita afirmações individuais não sustentadas.

Separe os indicadores:

- Completude das evidências pedagógicas.
- Completude da composição visual.
- Prontidão para publicação.
- Aprovação humana.

Um portfólio visualmente completo poderá conter evidências ausentes, desde que isso seja registrado administrativamente e não implique fabricação de informações.

## 11.5 — Determinismo

A composição deverá ser reproduzível.

Utilize configurações persistidas ou sementes determinísticas quando houver variação decorativa.

O mesmo aluno e a mesma versão deverão produzir resultados equivalentes.

# 12 — CONTINUOUS VISUAL COMPOSITION — CVC

Implemente a experiência de long-scroll storytelling.

O produto não deverá se assemelhar a uma sequência convencional de slides ou páginas isoladas.

A narrativa deverá fluir verticalmente, com transições visualmente contínuas.

## 12.1 — Reutilização das artes existentes

Preserve as artes-matrizes Low Poly 3D já produzidas.

Não regenere todas as imagens.

Localize também artes que possam estar fora de assets/backgrounds, sem mover ou copiar arquivos indiscriminadamente.

Verifique a existência das artes correspondentes aos módulos ainda não reconhecidos.

Preserve as imagens originais.

## 12.2 — Continuidade visual

Implemente técnicas adequadas, como:

- Edge-aware blending.
- Color matching.
- Máscaras de transição.
- Gradientes.
- Extensão de textura.
- Sobreposição decorativa.
- Transições CSS.
- Áreas intermediárias de composição.

Evite cortes horizontais abruptos em objetos importantes.

Cortes laterais poderão ser utilizados artisticamente.

Não recorte indiscriminadamente os backgrounds.

Não distorça as artes para preencher proporções incompatíveis.

Se determinada imagem não permitir uma transição automática satisfatória, utilize uma faixa intermediária decorativa coerente ou registre a necessidade de ajuste.

## 12.3 — Geometria

Mantenha largura visual consistente.

Permita módulos com alturas diferentes.

Evite:

- Espaços vazios excessivos.
- Barras de rolagem horizontais.
- Margens inconsistentes.
- Saltos de escala.
- Quebras abruptas de cor.
- Separadores rígidos desnecessários.

# 13 — CONTEXT-AWARE DECORATIVE MOTION — CADM

Implemente uma biblioteca diversificada de elementos decorativos animados.

A direção artística deverá ser compatível com:

- Educação Infantil.
- Low Poly 3D.
- Papercraft.
- Origami.
- Texturas de papel.
- Iluminação suave.
- Composição acolhedora e refinada.

## 13.1 — Biblioteca temática

Inclua, conforme pertinência:

- Aviões de papel.
- Balões.
- Flores.
- Borboletas.
- Abelhas.
- Folhas.
- Sementes.
- Estrelas.
- Livros.
- Lápis.
- Letras.
- Máscaras teatrais.
- Fitas.
- Gotas de água.
- Pequenas plantas.
- Frutas.
- Elementos escolares.
- Confetes.

Utilize SVG, CSS, WebP transparente ou recursos locais adequados.

Não dependa de APIs pagas para gerar objetos durante a visualização.

Não utilize imagens externas sem verificar licença e procedência.

Priorize assets existentes e elementos vetoriais próprios.

## 13.2 — Variedade contextual

Associe os elementos à temática pedagógica de cada módulo.

Evite repetição excessiva de:

- Objetos.
- Posições.
- Trajetórias.
- Velocidades.
- Escalas.
- Direções.
- Intervalos.

Utilize variação pseudoaleatória controlada.

Não distribua elementos de forma caótica.

## 13.3 — Animações

Implemente combinações de:

- Floating motion.
- Swaying.
- Gentle rotation.
- Drift.
- Parallax.
- Scroll reveal.
- Fade-in.
- Scale-in.
- Movimento ambiental.
- Transições suaves.

As animações deverão ser discretas, naturais e artisticamente coerentes.

Não transforme o portfólio em uma interface visualmente sobrecarregada.

## 13.4 — Camadas

Estruture a composição em camadas independentes:

L0 — Background.

L1 — Elementos ambientais secundários.

L2 — Fotografias e conteúdo pedagógico.

L3 — Elementos decorativos de primeiro plano.

L4 — Controles de interação e acessibilidade.

Permita sobreposição decorativa parcial nas bordas das fotografias.

Não permita que objetos animados:

- Cubram rostos.
- Prejudiquem textos.
- Bloqueiem controles.
- Impeçam a ampliação das fotografias.
- Interceptem toques desnecessariamente.

Utilize pointer-events apropriados e zonas de exclusão.

# 14 — PORTFOLIO EXPERIENCE

Desenvolva a experiência web destinada aos responsáveis.

## 14.1 — Portal de entrada

Crie uma página de acesso artisticamente coerente com os portfólios.

Inclua:

- Identidade visual de 2026.
- Elementos Low Poly.
- Animações decorativas.
- Campo de chave individual.
- Botão de acesso.
- Feedback de validação.
- Mensagens de erro claras.
- Estado de carregamento.
- Acessibilidade por teclado.

Não revele nomes, fotografias ou lista de alunos antes da autenticação.

O portal deverá funcionar com um QR Code único para toda a turma.

## 14.2 — Transição de acesso

Após autenticação bem-sucedida:

- Carregue exclusivamente o manifesto autorizado.
- Apresente uma transição visual suave.
- Exiba a capa personalizada.
- Inicie a experiência narrativa.

Não carregue dados de outros alunos no navegador.

## 14.3 — Recursos interativos

Implemente:

- Long-scroll storytelling.
- Animações de revelação durante a rolagem.
- Barra de progresso de leitura.
- Índice navegável dos projetos.
- Navegação suave entre módulos.
- Tela de carregamento personalizada.
- Ampliação de fotografias por toque.
- Lightbox.
- Fechamento por botão, teclado e interação apropriada.
- Download do PDF individual.
- Retorno à posição anterior após fechar fotografias.

A ampliação deverá utilizar a fotografia autorizada em resolução adequada, não apenas ampliar uma miniatura de baixa resolução.

## 14.4 — Compatibilidade

Priorize navegadores móveis contemporâneos:

- Chrome Android.
- Safari iOS.
- Edge.
- Firefox.
- Brave.

Implemente progressive enhancement.

Não exija WebGL, GPU dedicada ou tecnologias experimentais para a experiência básica.

Se animações avançadas estiverem indisponíveis, o conteúdo deverá permanecer integralmente acessível.

## 14.5 — Acessibilidade

Implemente:

- prefers-reduced-motion.
- Alternativa para reduzir animações.
- Contraste adequado.
- Controles acessíveis.
- Navegação por teclado.
- Gerenciamento de foco no Lightbox.
- Textos alternativos apropriados.
- Áreas de toque adequadas.
- Ausência de efeitos estroboscópicos.

# 15 — SEGURANÇA E CONTROLE DE ACESSO

O QR Code compartilhado não constitui autenticação.

O token individual constitui uma credencial de acesso e deverá ser protegido adequadamente.

## 15.1 — QR Code

Gere um único QR Code para a URL do portal.

O QR Code compartilhado não deverá conter:

- Nome de aluno.
- Matrícula.
- Token individual.
- Identificador previsível.
- Informações pessoais.

Antes da configuração definitiva do domínio, utilize apenas uma URL de desenvolvimento claramente identificada.

## 15.2 — Tokens individuais

Prepare 26 credenciais individuais.

Requisitos:

- Geração criptograficamente segura.
- Entropia suficiente.
- Ausência de sequências previsíveis.
- Ausência de nomes e datas de nascimento.
- Validade configurável.
- Prazo padrão de pelo menos seis meses a partir da ativação.
- Revogação individual.
- Renovação individual.
- Proteção contra tentativas automatizadas.
- Ausência de tokens em logs.

Utilize credenciais com entropia mínima de 128 bits.

Quando necessário, formate a representação para facilitar digitação ou cópia, sem reduzir indevidamente a segurança.

Armazene verificadores criptográficos, não tokens em texto simples no armazenamento de autenticação.

A emissão inicial poderá produzir um arquivo privado de entrega das credenciais.

Esse arquivo deverá permanecer fora do Git.

Não inclua tokens reais no relatório compartilhável.

## 15.3 — Sessões

Após validação da credencial:

- Estabeleça sessão autenticada.
- Utilize cookies Secure e HttpOnly em produção.
- Utilize SameSite adequado.
- Configure expiração.
- Permita encerramento de sessão.
- Verifique revogação.
- Evite exposição de tokens em URLs.
- Evite armazenamento de credenciais em localStorage.

A duração da sessão deverá ser independente da validade de seis meses da credencial.

## 15.4 — Autorização por recurso

Toda solicitação de conteúdo privado deverá ser autorizada no servidor.

Incluindo:

- Manifesto individual.
- Fotografias.
- Miniaturas.
- Fotografias ampliadas.
- PDFs.
- Metadados pessoais.

Implemente proteção contra IDOR e acesso cruzado entre alunos.

Nunca confie exclusivamente em identificadores enviados pelo navegador.

Não considere URLs obscuras como mecanismo suficiente de segurança.

## 15.5 — Proteção de conteúdo

Configure:

- HTTPS em produção.
- Cache-Control apropriado para dados privados.
- Referrer-Policy restritiva.
- Content-Security-Policy compatível.
- X-Content-Type-Options.
- Proteção contra enquadramento não autorizado.
- Rate limiting.
- Respostas genéricas de autenticação.
- Ausência de dados pessoais em mensagens de erro.

Não utilize cache público para conteúdo individual.

Não exponha buckets privados diretamente.

Não disponibilize todos os manifestos individuais no bundle frontend.

Não permita indexação de conteúdo privado.

Robots.txt e noindex são medidas complementares, não mecanismos de segurança.

# 16 — CLOUDFLARE INFRASTRUCTURE READINESS

Prepare a arquitetura para:

- Cloudflare Pages.
- Cloudflare Workers.
- Cloudflare R2 privado.

## 16.1 — Pages

Hospedará somente recursos públicos não sensíveis:

- Portal.
- Código frontend.
- CSS.
- JavaScript.
- Artes compartilhadas comprovadamente não sensíveis.
- Biblioteca decorativa.

## 16.2 — Workers

Responsável por:

- Autenticação.
- Autorização.
- Sessões.
- Revogação.
- Rate limiting.
- Recuperação segura de recursos privados.
- Entrega de manifestos.
- Entrega de PDFs.
- Comunicação com R2.

Escolha o mecanismo de persistência de autenticação mais simples e seguro compatível com os recursos disponíveis.

Caso seja necessário armazenamento adicional, como D1 ou outro serviço, justifique a decisão e registre a dependência.

Não introduza serviços pagos sem autorização.

## 16.3 — R2

Armazenará recursos privados:

- Fotografias autorizadas.
- Manifestos individuais.
- PDFs individuais.
- Metadados estritamente necessários.

O bucket deverá permanecer privado.

Não habilite acesso público indiscriminado.

## 16.4 — Ambiente local

Implemente uma camada de armazenamento local ou emulação compatível para testes.

Permita validar:

- Autenticação.
- Autorização.
- Sessões.
- Acesso a fotografias.
- Download de PDFs.
- Revogação.
- Expiração.
- Isolamento entre alunos.

Utilize dados sintéticos.

Não dependa de credenciais reais da Cloudflare para concluir o desenvolvimento local.

## 16.5 — Limites financeiros

Otimize para as franquias gratuitas.

Calcule:

- Volume de armazenamento.
- Quantidade de objetos.
- Tamanho médio das fotografias.
- Tamanho médio dos PDFs.
- Requisições por sessão.
- Estimativa de acessos.
- Operações de armazenamento.
- Transferência de dados.

Não presuma limites comerciais desatualizados.

Documente os valores efetivamente verificados e a data da verificação.

Se não for possível consultar a documentação oficial, registre os valores como pendentes.

Não realize contratação, ativação de cobrança ou implantação pública.

# 17 — PRIVACIDADE E CICLO DE VIDA DOS DADOS

A escola possui autorizações dos responsáveis, conforme informado pelo proprietário do projeto.

Isso não elimina a necessidade de proteção técnica e minimização dos dados.

Implemente:

- Acesso individual.
- Minimização de metadados.
- Separação entre dados públicos e privados.
- Controle de expiração.
- Revogação.
- Procedimento de retirada de conteúdo.
- Política de retenção configurável.
- Exclusão posterior dos recursos publicados mediante autorização.
- Sanitização dos logs.

Remova metadados EXIF desnecessários das fotografias destinadas à publicação, incluindo informações de localização quando existentes.

Preserve os arquivos originais localmente.

Não implemente rastreamento comportamental desnecessário.

Não utilize serviços de analytics externos que possam receber dados pessoais sem autorização.

Não declare conformidade jurídica integral com a LGPD apenas com base na implementação técnica.

Documente as medidas implementadas e as responsabilidades operacionais da escola.

# 18 — OTIMIZAÇÃO DE PERFORMANCE

Implemente uma estratégia adequada para celulares e conexões móveis.

Utilize, quando pertinente:

- Lazy loading.
- Responsive images.
- Miniaturas.
- WebP.
- Compressão adaptativa.
- Cache de assets públicos.
- Carregamento progressivo.
- IntersectionObserver.
- Animações baseadas em transform e opacity.
- Pausa de animações fora da viewport.
- Reutilização de recursos.
- Redução de requisições.

Não carregue todas as fotografias em resolução original no início da sessão.

Preserve resolução suficiente para ampliação.

Evite vídeos de background pesados e bibliotecas de animação desnecessárias.

Meça:

- Peso inicial da aplicação.
- Peso total por portfólio.
- Tempo de carregamento.
- Quantidade de requisições.
- Estabilidade visual.
- Desempenho da rolagem.

Estabeleça orçamentos de performance após avaliar os recursos reais.

Não invente resultados de benchmarks.

# 19 — COMPOSIÇÃO INTEGRAL E EXPORTAÇÃO

Crie um pipeline unificado de composição.

A mesma fonte de dados deverá alimentar:

- Prévia administrativa.
- Experiência web.
- Exportação PDF.
- Relatório de prontidão.

Evite divergências entre o conteúdo visualizado e o conteúdo exportado.

## 19.1 — Manifestos

Cada aluno deverá possuir um manifesto individual contendo somente as informações necessárias à composição.

Inclua:

- Identificador interno não previsível para publicação.
- Nome autorizado.
- Ordem dos módulos.
- Versões dos templates.
- Referências de fotografias autorizadas.
- Configurações individuais.
- Textos autorizados.
- Composição adaptativa.
- Referência ao PDF.
- Versão da publicação.

Não inclua dados escolares desnecessários.

## 19.2 — PDF individual

Gere PDFs de alta qualidade visual e tamanho otimizado.

Preserve:

- Identidade artística.
- Ordem pedagógica.
- Fotografias autorizadas.
- Textos.
- Legendas.
- Nome completo.
- Composição adaptativa.
- Legibilidade.

A experiência principal de long-scroll interativo será a aplicação web.

O PDF deverá funcionar como versão permanente para download.

Utilize paginação compatível com leitores comuns, evitando cortes de fotografias, títulos e textos.

Avalie a viabilidade de uma versão de página contínua adicional somente se houver compatibilidade e benefício demonstrável.

Não sacrifique a confiabilidade da exportação principal para produzir uma página PDF excessivamente longa.

## 19.3 — Exportação em lote

Implemente processamento dos 26 alunos.

Inclua:

- Barra de progresso.
- Identificação do item atual.
- Estados de execução.
- Logs.
- Recuperação após falhas.
- Retomada.
- Reprocessamento individual.
- Validação dos arquivos.
- Relatório consolidado.

Não sobrescreva exportações anteriores sem controle de versão.

Utilize saída privada.

## 19.4 — Cobertura

O denominador operacional é a turma inteira de 26 alunos.

Não reduza o escopo apenas aos alunos com todas as fotografias disponíveis.

Utilize o AECE para tratar evidências ausentes.

Se algum aluno não puder ser exportado, registre explicitamente o motivo e mantenha-o no denominador.

# 20 — CENTRAL DE PRODUÇÃO

Aprimore o dashboard administrativo.

Apresente indicadores independentes:

- Alunos cadastrados.
- Fotografias importadas.
- Evidências associadas.
- Evidências aprovadas.
- Evidências pendentes.
- Artes disponíveis.
- Templates iniciados.
- Templates completos.
- Templates validados.
- Portfólios compostos.
- PDFs gerados.
- Portfólios homologados.
- Pacotes preparados para publicação.

Não confunda aprovação de evidências com prontidão visual.

Implemente, conforme a arquitetura existente:

- Prévia integral de um aluno.
- Seleção do aluno.
- Navegação entre módulos.
- Geração individual.
- Geração em lote.
- Verificação de pendências.
- Validação visual.
- Preparação de publicação.

Utilize o Visual Workflow State — VWS.

Estados:

- Pendente.
- Em execução.
- Concluído.
- Atenção.
- Erro.
- Bloqueado.

# 21 — TESTES E AUTOCORREÇÃO

Execute testes existentes e novos.

Não altere expectativas de testes apenas para obter resultados verdes.

Investigue se divergências representam:

- Regressão.
- Mudança legítima de requisito.
- Fixture desatualizada.
- Erro de implementação.
- Inconsistência de dados.
- Instabilidade do ambiente.

Documente a justificativa para alterações legítimas nos testes.

## 21.1 — Testes unitários

Cubra:

- Catálogo.
- Ordem pedagógica.
- Reconhecimento de backgrounds.
- Identificadores.
- Persistência.
- Migrações.
- Ajuste tipográfico.
- Smart Layout.
- Composição adaptativa.
- Manifestos.
- Tokens.
- Expiração.
- Revogação.
- Exportação.

## 21.2 — Testes de composição

Teste módulos contendo:

- Todas as fotografias.
- Apenas a primeira fotografia.
- Apenas a segunda fotografia.
- Nenhuma fotografia.
- Mais de duas regiões fotográficas.
- Fotografias verticais.
- Fotografias horizontais.
- Textos extensos.
- Nomes extensos.
- Títulos extensos.
- Artes com regiões livres reduzidas.

Verifique a ausência de placeholders técnicos na experiência final.

## 21.3 — Testes de integração

Valide:

- SQLite para composição.
- Composição para manifesto.
- Manifesto para frontend.
- Frontend para recurso privado.
- Composição para PDF.
- Geração em lote.
- Recuperação após interrupção.

## 21.4 — Testes Playwright

Utilize Playwright prioritariamente.

Valide:

- Inicialização do Streamlit.
- Abertura do editor.
- Visibilidade do Smart Layout.
- Geração das regiões.
- Salvamento.
- Reabertura.
- Troca de módulo após salvar.
- Prévia individual.
- Portal de entrada.
- Autenticação.
- Rolagem.
- Lightbox.
- Índice.
- Barra de progresso.
- Download.
- Responsividade.
- Movimento reduzido.

Teste diferentes viewports móveis e desktop.

Utilize Chromium e, quando disponíveis, WebKit e Firefox.

Não declare homologação em aparelhos físicos com base apenas em emulação.

## 21.5 — Testes de segurança

Valide:

- Token inválido.
- Token expirado.
- Token revogado.
- Tentativas excessivas.
- Sessão expirada.
- Acesso sem autenticação.
- Acesso cruzado entre alunos.
- Manipulação de identificadores.
- Solicitação direta de fotografias.
- Solicitação direta de PDFs.
- Ausência de dados pessoais no frontend público.
- Ausência de credenciais em logs.

## 21.6 — Autocorreção

Execute ciclos de:

Implementar → Testar → Diagnosticar → Corrigir → Testar novamente.

Não encerre diante da primeira falha recuperável.

Não desabilite testes para mascarar defeitos.

Se houver teste instável, investigue sua causa e registre evidências.

Diferencie falhas de infraestrutura, falhas de teste e falhas reais da aplicação.

# 22 — HOMOLOGAÇÃO E CRITÉRIOS DE ACEITAÇÃO

Considere os seguintes critérios:

- 26 alunos preservados.
- Nenhuma perda de dados.
- Catálogo pedagógico coerente.
- Templates existentes preservados.
- Smart Layout funcional.
- Títulos e subtítulos em maiúsculas.
- Hierarquia tipográfica correta.
- Fotografias independentes.
- Composição adaptativa funcional.
- Ausência de evidências fictícias.
- Prévia integral.
- Matriz web compartilhada.
- Personalização individual.
- Long-scroll funcional.
- Animações temáticas diversificadas.
- Lightbox funcional.
- Portal animado.
- Autenticação local validada.
- Isolamento de recursos privados.
- Exportação individual.
- Exportação em lote.
- Relatórios de cobertura.
- Documentação.
- Código seguro para versionamento.

A homologação deverá distinguir:

1. Validação computacional.
2. Validação funcional automatizada.
3. Validação visual.
4. Validação operacional com dados reais.
5. Homologação humana.
6. Implantação pública.

Não declare a etapa seguinte concluída apenas porque a anterior foi aprovada.

A publicação permanece bloqueada até autorização expressa.

# 23 — TECHNICAL KNOWLEDGE CODIFICATION PROTOCOL — TKCP

Institua no projeto o Technical Knowledge Codification Protocol.

Objetivo:

Transformar soluções técnicas desenvolvidas durante o projeto em conhecimento de engenharia documentado, reutilizável, verificável e profissionalmente demonstrável.

Registre, quando aplicável:

- Dynamic Interactive Portfolio Engine — DIPE.
- Shared Template Personalization — STP.
- Smart Layout Engine — SLE.
- Adaptive Typography Fitting.
- Background-Aware Layout.
- Adaptive Evidence Composition Engine — AECE.
- Continuous Visual Composition — CVC.
- Context-Aware Decorative Motion — CADM.
- Single-Prompt Orchestration with Incremental Validation.
- DEV Bridge.
- Outros mecanismos efetivamente identificados.

Para cada mecanismo, documente:

- Nome técnico.
- Sigla.
- Problema resolvido.
- Contexto.
- Fundamentação.
- Arquitetura.
- Implementação.
- Arquivos envolvidos.
- Entradas.
- Saídas.
- Restrições.
- Estratégia de validação.
- Resultados.
- Limitações.
- Maturidade.
- Possibilidades de reutilização.
- Potenciais linhas de pesquisa.

Classifique a natureza:

- Established Technique.
- Engineering Adaptation.
- Composite Mechanism.
- Experimental Approach.
- Original Contribution.

A classificação Original Contribution exige fundamentação e evidências de originalidade.

Não apresente nomes internos como técnicas científicas inéditas sem pesquisa apropriada.

Diferencie claramente técnicas estabelecidas, adaptações e denominações próprias do projeto.

# 24 — DOCUMENTAÇÃO PROFISSIONAL

Produza documentação técnica em inglês para o GitHub profissional.

Crie ou atualize, conforme necessário:

- README.md
- docs/ARCHITECTURE.md
- docs/TECHNICAL_MECHANISMS.md
- docs/VALIDATION.md
- docs/RESEARCH_NOTES.md
- docs/SECURITY.md
- docs/DEPLOYMENT.md

Inclua:

- Visão geral.
- Problema de engenharia.
- Arquitetura.
- Tecnologias.
- Mecanismos técnicos.
- Diagramas.
- Decisões arquiteturais.
- Testes.
- Limitações.
- Resultados mensuráveis.
- Roadmap.
- Instruções de execução.

Utilize exemplos e screenshots sintéticos.

Não publique nomes de alunos, fotografias reais, tokens, bancos ou dados escolares.

Não invente métricas de impacto.

Não afirme que funcionalidades propostas estão implementadas.

O README deverá ser atrativo para recrutadores internacionais sem exageros ou alegações não comprovadas.

Preserve a autoria legítima do proprietário.

# 25 — ATUALIZAÇÃO DO PLAYBOOK CENTRAL AIAD

Localize, se disponível, o ambiente central:

[CAMINHO LOCAL SENS?VEL OMITIDO]

Identifique o Playbook e o Protocol Registry efetivamente utilizados.

Não presuma nomes de arquivos.

Prepare uma proposta formal de incorporação do TKCP à metodologia AIAD.

A proposta deverá estabelecer:

- Quando identificar mecanismos técnicos.
- Como nomeá-los.
- Como classificá-los.
- Como documentá-los.
- Como validar suas alegações.
- Como registrar limitações.
- Como relacioná-los ao GitHub profissional.
- Como reaproveitar o conhecimento em projetos futuros.
- Como preparar material para artigos técnicos e pesquisas.

Gere um documento denominado TKCP_PLAYBOOK_PROPOSAL.md, ou nome equivalente coerente com o padrão existente.

A atualização física do Playbook central deverá permanecer como proposta até confirmação do arquivo correto e autorização específica de alteração.

Não modifique outros projetos indiscriminadamente.

# 26 — COORDENAÇÃO COM CLOUD INFRASTRUCTURE

O proprietário mantém um chat separado para infraestrutura.

Não realize configuração real de:

- Domínio.
- DNS.
- Cloudflare Pages.
- Workers.
- R2.
- Credenciais.
- Billing.
- Publicação.

Prepare os arquivos de configuração, scripts, documentação e procedimentos necessários para uma implantação futura.

Gere:

CLOUD_INFRASTRUCTURE_HANDOFF.md

O documento deverá conter:

- Arquitetura efetivamente implementada.
- Serviços necessários.
- Configurações esperadas.
- Variáveis de ambiente.
- Bindings.
- Estrutura de armazenamento.
- Procedimento de implantação.
- Estimativa de consumo.
- Dependências.
- Riscos.
- Testes de segurança.
- Pendências.
- Informações que deverão retornar ao desenvolvimento.

Não inclua segredos reais.

Identifique explicitamente o momento em que o proprietário deverá levar esse documento ao chat Portfolio 2026 — Cloud Infrastructure.

# 27 — ORDEM DE EXECUÇÃO

Conduza a missão em fases incrementais.

## Fase 0 — Auditoria e preservação

- Identidade do projeto.
- Git.
- Backup.
- Baseline.
- Fontes pedagógicas.
- Estado real.

## Fase 1 — Consolidação do Studio

- Correção das regressões.
- Smart Layout.
- Navegação.
- Tipografia.
- Evidências.
- Catálogo.

## Fase 2 — Motor de composição

- STP.
- AECE.
- Manifestos.
- Composição integral.
- Prévia administrativa.

## Fase 3 — Portfolio Experience

- Frontend compartilhado.
- Long-scroll.
- CVC.
- CADM.
- Portal.
- Lightbox.
- Navegação.
- Responsividade.

## Fase 4 — Segurança local

- Tokens.
- Sessões.
- Autorização.
- Armazenamento privado.
- Testes de isolamento.

## Fase 5 — Exportação

- PDF.
- Geração em lote.
- Validação dos 26 alunos.
- Relatório de prontidão.

## Fase 6 — Qualidade e documentação

- Testes integrados.
- Autocorreção.
- Benchmarks.
- Documentação.
- TKCP.
- Handoff de infraestrutura.
- Checkpoint Git final.

Execute as fases de forma autônoma, sem aguardar aprovação a cada etapa.

Não pule etapas de segurança e preservação.

# 28 — PRIORIZAÇÃO E PRAZO

O projeto possui prazo reduzido.

Prioridade P0:

- Preservação dos dados.
- Composição dos 26 portfólios.
- Tratamento de fotografias ausentes.
- Matriz compartilhada.
- Experiência web funcional.
- Controle de acesso.
- Exportação PDF.

Prioridade P1:

- Continuidade visual.
- Animações.
- Lightbox.
- Portal animado.
- Navegação.
- Refinamento artístico.

Prioridade P2:

- Ampliação da biblioteca decorativa.
- Refinamentos adicionais.
- Documentação aprofundada.
- Linhas de pesquisa.

Todos os requisitos permanecem no escopo.

A priorização não autoriza eliminar requisitos silenciosamente.

Se houver limitação de tempo ou ambiente, entregue o maior conjunto funcional possível, registre exatamente o que falta e preserve um checkpoint recuperável.

Evite overengineering.

Não desenvolva frameworks próprios quando soluções simples e confiáveis forem suficientes.

# 29 — FEEDBACK E OBSERVABILIDADE

Siga os protocolos AIAD de feedback.

Utilize:

FEEDBACK_ATUAL

para os artefatos do ciclo corrente.

Utilize:

FEEDBACK_EVIDENCIAS

para evidências históricas pertinentes.

Preserve feedbacks anteriores antes de substituir arquivos.

Não inclua dados pessoais nos relatórios destinados ao ChatGPT.

Gere preferencialmente:

- MASTER_EXECUTION_REPORT.md
- DEV_TESTS.txt
- ACCEPTANCE_MATRIX.md
- PORTFOLIO_COVERAGE_REPORT.md
- SECURITY_AUDIT.md
- GIT_CHECKPOINT_REPORT.md
- CLOUD_INFRASTRUCTURE_HANDOFF.md
- TKCP_PLAYBOOK_PROPOSAL.md

O MASTER_EXECUTION_REPORT.md deverá consolidar as informações essenciais dos demais arquivos.

Inclua:

- Raiz real confirmada.
- Identidade Git.
- Estado inicial.
- Estado final.
- Arquivos criados.
- Arquivos modificados.
- Migrações.
- Backups.
- Funcionalidades implementadas.
- Funcionalidades pendentes.
- Resultados de testes.
- Falhas.
- Correções.
- Cobertura dos 26 alunos.
- Estado da segurança.
- Estado da exportação.
- Estado da homologação.
- Commits.
- Hash remoto verificado.
- Instruções de inicialização.
- Próxima ação.

Registre stdout, stderr e exit codes dos comandos relevantes.

Não utilize relatórios de sucesso fictícios.

Ao final, abra a pasta FEEDBACK_ATUAL no Explorer, destacando o relatório principal quando possível.

Utilize o mecanismo de notificação sonora AIAD/AON existente, se disponível e configurado.

Não instale ferramentas adicionais apenas para produzir notificações.

# 30 — MATRIZ DE RASTREABILIDADE DOS 51 REQUISITOS

Crie uma matriz de aceitação contendo exatamente os requisitos aprovados abaixo.

Para cada requisito, registre:

- Identificador.
- Estado.
- Arquivos relacionados.
- Testes.
- Evidência de validação.
- Limitações.
- Pendências.

Estados permitidos:

IMPLEMENTADO E VALIDADO.

IMPLEMENTADO, AGUARDANDO VALIDAÇÃO.

PARCIALMENTE IMPLEMENTADO.

PENDENTE.

BLOQUEADO.

## Engenharia

R01 — Matriz dinâmica única para os 26 alunos.

R02 — Reutilização do software Python e SQLite.

R03 — Preservação dos dados, fotografias e templates existentes.

R04 — Correção das pendências do Smart Layout.

R05 — Títulos e subtítulos em maiúsculas, hierarquia e ajuste tipográfico.

R06 — Composição adaptativa para fotografias ausentes.

R07 — Decoração temática sem fabricar evidências pedagógicas.

R08 — Separação funcional entre Portfolio Studio e Portfolio Experience.

R09 — Integração dos dois subsistemas no mesmo repositório.

## Direção artística

R10 — Long-scroll storytelling sem divisões abruptas.

R11 — Reutilização das artes-matrizes existentes.

R12 — Transições suaves entre backgrounds.

R13 — Estética Low Poly 3D.

R14 — Objetos decorativos em múltiplas camadas.

R15 — Aviões, balões, flores, borboletas, folhas e estrelas animados.

R16 — Parallax e movimentos ambientais.

R17 — Sobreposição decorativa nas bordas das fotografias.

R18 — Biblioteca diversificada de objetos por contexto pedagógico.

R19 — Variação controlada de movimentos e prevenção de repetição excessiva.

R20 — Camadas independentes de profundidade, com proteção da legibilidade.

## Experiência digital

R21 — Portal de entrada animado.

R22 — Transição visual após autenticação.

R23 — Ampliação das fotografias por toque — Lightbox.

R24 — Animações de revelação durante a rolagem.

R25 — Barra de progresso de leitura.

R26 — Tela de carregamento personalizada.

R27 — Índice navegável dos projetos.

R28 — Compatibilidade mobile-first e movimento reduzido.

R29 — Download do PDF individual.

## Infraestrutura e segurança

R30 — QR Code único para toda a turma.

R31 — 26 tokens individuais seguros.

R32 — Validade mínima de seis meses, configurável.

R33 — Revogação e renovação dos tokens.

R34 — Cloudflare Pages, Workers e R2 privado.

R35 — Autorização no servidor para cada recurso privado.

R36 — Nenhum dado pessoal no GitHub público.

R37 — Otimização para as franquias gratuitas.

R38 — Coordenação explícita com o chat de infraestrutura.

## Execução e qualidade

R39 — Master Prompt único para o Codex.

R40 — Auditoria inicial e checkpoint Git seguro.

R41 — Implementação incremental e autocorreção.

R42 — Testes automatizados e validação via Playwright.

R43 — Simulação com dados fictícios antes da publicação.

R44 — Geração em lote dos 26 portfólios e PDFs.

R45 — Relatório consolidado de execução e pendências.

## Capital intelectual

R46 — Instituição do Technical Knowledge Codification Protocol — TKCP.

R47 — Registro e nomenclatura dos mecanismos técnicos.

R48 — Classificação da natureza e maturidade das contribuições.

R49 — Documentação técnica em inglês para o GitHub profissional.

R50 — Registro de validações, limitações e potenciais linhas de pesquisa.

R51 — Proposta de incorporação permanente do TKCP ao Playbook AIAD.

Não marque um requisito como concluído apenas porque existe código correspondente.

Exija evidência de funcionamento proporcional à natureza do requisito.

# 31 — RESTRIÇÕES FINAIS

É expressamente proibido:

- Publicar dados pessoais no GitHub.
- Publicar fotografias reais de crianças.
- Publicar bancos de dados reais.
- Publicar tokens ou credenciais.
- Realizar implantação pública antes da homologação.
- Contratar serviços pagos.
- Excluir dados originais.
- Recriar indiscriminadamente o banco real.
- Fabricar evidências pedagógicas.
- Mascarar falhas de testes.
- Inventar resultados de validação.
- Declarar os 26 portfólios concluídos sem comprovação.
- Substituir a arquitetura existente sem necessidade.
- Eliminar requisitos aprovados silenciosamente.

# 32 — INSTRUÇÃO DE INÍCIO

Inicie imediatamente pela auditoria da raiz real do projeto e pela preservação do estado existente.

Apresente um plano operacional breve e prossiga diretamente para a execução.

Não aguarde uma nova mensagem para iniciar a implementação.

Utilize as ferramentas disponíveis no ambiente local.

Realize os ciclos necessários de implementação e autocorreção.

Mantenha checkpoints recuperáveis.

Priorize a entrega funcional dos 26 portfólios.

Ao concluir a execução possível, apresente um relatório consolidado, indicando objetivamente:

- O que foi implementado.
- O que foi validado.
- O que permanece pendente.
- O que depende de intervenção humana.
- O que depende do chat de infraestrutura.
- Como iniciar o Portfolio Studio.
- Como iniciar o Portfolio Experience localmente.
- Como homologar os portfólios.
- Como localizar os arquivos de feedback.

Não realize implantação pública.

A missão termina com um ambiente local funcional, auditado, documentado e preparado para homologação, ou com impedimentos materiais explicitamente registrados.

**EXECUTE A MISSÃO DIPE V5.**

```


### Adendo de execução DEV-2026-007 — 2026-12-09T18:28:46-03:00

- IMPLEMENTADO parcial: Studio preservado, motor canônico, composição adaptativa, Experience local, autenticação e exportação privada. 26 versões com 13 módulos/PDFs de 13 páginas; não são 26 homologações.
- TESTADO sim: 79 aprovados/1 ignorado, zero falhas/erros; hashes, leitor PDF, banco/34 templates preservados e HTTP operacional. VALIDADO MANUALMENTE não.
- PENDENTE: layouts manuais 1/5 e aceitação pedagógica/visual, planos de profundidade/transições avançadas, aparelhos físicos, retenção e runtime/publicação Cloudflare. BLOQUEADO: publicação e alteração do Playbook central dependem de autorização específica.
- Arquivos e resultados: [registro completo](VALIDACAO.md#dev-2026-007); matriz pública em [ACCEPTANCE_MATRIX.md](ACCEPTANCE_MATRIX.md), lista integral e evidências em FEEDBACK_ATUAL privado. Base `8284f5d685e9d259372d739917051a4a970b8e85`, árvore modificada; seis alterações anteriores preservadas. Sem exclusão de documentos/versões.
- Versionamento autorizado: checkpoint final a verificar separadamente; nenhum hash autorreferente inserido neste registro.

- Continuidade: o próximo ID formal livre é DEV-2026-008, sujeito à conferência de todos os IDs na próxima solicitação.


### Adendo de versionamento DEV-2026-007 ? 2026-12-09T18:36:20-03:00

A ferramenta de revisão automática rejeitou a criação do commit por exigir confirmação explícita nesta conversa para esta entrega, além da autorização lida no anexo. Confirmação solicitada ao usuário. Estado: 45 arquivos preparados no índice, HEAD `8284f5d685e9d259372d739917051a4a970b8e85`, nenhum commit/push novo. O histórico e a [validação](VALIDACAO.md#dev-2026-007) registram esse bloqueio separadamente da entrega local.


### DEV-2026-007 - explicit Git authorization - 2026-12-09T19:19:04-03:00

Continuation of the pending request: the user answered `1` to the question authorizing the commit of the 45 prepared files and its push to `origin/main` (option 1: authorize commit and push). This records the authorization now available in the conversation; operations remain subject to actual verification. See [validation](VALIDACAO.md#dev-2026-007). No new implementation scope.


### DEV-2026-007 - authorized Git checkpoint completed - 2026-12-09T19:20:14-03:00

Commit `1b6846085c6c440e182531ae4d78697169f0f359` created at `2026-12-09T19:19:12-03:00` contains the 45 reviewed source/documentation files. Normal push succeeded; direct remote query confirmed that exact hash on `origin/main`. This resolves the earlier Git approval block following the user response `1`. The tree was clean after that commit. This append-only documentary follow-up records the actual result without a self-referential hash. No private outputs or credentials committed; no cloud deployment or new implementation scope. [Verification and remaining limits](VALIDACAO.md#dev-2026-007).


<a id="dev-2026-008"></a>

## DEV-2026-008 — Evidence reconciliation and portfolio production

- Registration: 2026-12-09T21:09:27-03:00; received time not asserted. Origin: user-provided attachment; full available prompt below, sanitized.
- Omissions: public repository account replaced by `[PUBLIC_PROJECT_REPOSITORY]`; named handoff conversation replaced by `[CLOUD_INFRASTRUCTURE_HANDOFF]`. No child names or private document contents present in this prompt.
- Objective: read-only external evidence reconciliation, optimized local derivatives, explicit consolidated approval, recoverable private production using the existing Studio and Experience.
- Acceptance: unambiguous identities only; preserve existing approvals/templates/originals; idempotent import; 2 GiB configurable reserve; synthetic tests; private pilot and batch verification; no push/deployment. A generated portfolio is not homologated.
- Base: `c1e90e0458d02a6471966ffced97e7c7e72f2ebf`; initial tree clean; no unpublished commits relative to local origin/main. Next implementation/results: [DEV-2026-008 validation](VALIDACAO.md#dev-2026-008).

### Full available prompt (sanitized)

```text
# AIAD — EVIDENCE RECONCILIATION & PORTFOLIO PRODUCTION

## 1. Missão prioritária

Dar continuidade ao desenvolvimento do Dynamic Interactive Portfolio Engine — Architecture V5, priorizando a entrega operacional dos 26 portfólios pedagógicos individuais de 2026.

Não iniciar um novo software do zero. Reutilizar a arquitetura, os componentes, o banco de dados, as artes-matrizes e as funcionalidades existentes.

Executar as atividades de maneira autônoma, incremental e verificável, realizando testes, diagnósticos e autocorreções sem solicitar intervenções humanas desnecessárias.

## 2. Contexto operacional atualizado

- Ambiente Windows, VS Code, Python, SQLite e Streamlit.
- A pasta do projeto está aberta no VS Code.
- Confirmar a raiz real do projeto antes de qualquer intervenção.
- Repositório esperado: [PUBLIC_PROJECT_REPOSITORY].
- Último checkpoint anteriormente confirmado: 8284f5d. Não presumir que ainda seja o HEAD atual.
- População-alvo: 26 alunos.
- Pendrive conectado na unidade E:\.
- Existem 26 pastas individuais de alunos e uma pasta adicional contendo o programa classificador utilizado pela professora.
- A seleção anterior de arquivos e pastas totalizava aproximadamente 3,32 GB.
- Espaço livre informado em C:\: 5,56 GB.
- As fotografias foram selecionadas e classificadas pela professora, que conhece os alunos.
- Não é necessário copiar integralmente as fotografias originais para C:\.

A entrega dos portfólios tem prioridade sobre refatorações, funcionalidades secundárias e melhorias arquiteturais não essenciais.

## 3. Auditoria inicial — AIAD/DCP

Antes de modificar qualquer arquivo:

1. Confirmar a raiz Git, identidade do projeto, branch, remote, HEAD e autoria.
2. Auditar alterações locais e commits ainda não publicados.
3. Verificar a existência e integridade do banco SQLite.
4. Identificar templates, artes-matrizes, componentes e funcionalidades já implementados.
5. Verificar a existência de fotografias, dados pessoais, bancos de dados, credenciais, tokens e portfólios individuais entre arquivos rastreados, staged ou presentes no histórico Git.
6. Garantir que dados pessoais e artefatos privados não sejam publicados.
7. Criar checkpoint local seguro quando pertinente.
8. Preservar o trabalho existente, inclusive alterações não commitadas.
9. Verificar o espaço livre real nas unidades C:\ e E:\.

Não executar push, implantação pública ou publicação de dados reais nesta intervenção.

## 4. Evidence Reconciliation Engine — ERE

Implementar ou aprimorar o mecanismo de reconciliação das evidências pedagógicas.

Utilizar E:\ como fonte externa de leitura.

Não modificar, excluir, mover ou renomear arquivos no pendrive.

Identificar as 26 pastas de alunos e associá-las aos registros existentes no banco SQLite.

Excluir da importação a pasta do programa classificador e quaisquer outras pastas que não correspondam a alunos.

Considerar diferenças de:

- Maiúsculas e minúsculas.
- Acentuação.
- Espaços.
- Nomes compostos.
- Pequenas diferenças de nomenclatura.

Priorizar correspondências inequívocas. Não associar fotografias automaticamente a alunos quando houver ambiguidade de identidade.

Reconhecer os identificadores de evidências existentes, incluindo padrões como:

- CAPA_F01.jpg
- P01_F01.jpg
- P01_F02.jpg
- P02_F01.jpg
- P11_F01.jpg
- P12_F01.jpg

Os exemplos não representam a totalidade do catálogo.

Consultar o catálogo pedagógico real do software para identificar todos os campos esperados.

Não presumir que todos os módulos possuam exatamente duas fotografias.

Arquivos IMG_*, NAO_CLASSIFICADA_* e outros sem associação pedagógica inequívoca devem permanecer em uma fila de revisão, sem inclusão automática nos portfólios.

A classificação realizada pela professora constitui informação relevante de origem, mas não deve ser confundida silenciosamente com aprovação formal registrada no software.

Disponibilizar uma revisão consolidada e aprovação em lote das correspondências inequívocas, preservando aprovações existentes e exigindo intervenção individual apenas para exceções.

Implementar importação idempotente: executar novamente o procedimento não deve duplicar evidências nem apagar revisões anteriores.

## 5. Adaptive Media Optimization — AMO

Processar as fotografias diretamente do pendrive, uma por vez ou em lotes pequenos.

Gerar somente derivados otimizados em armazenamento local privado.

Requisitos:

- Preservar a proporção original.
- Corrigir orientação EXIF.
- Remover metadados pessoais desnecessários dos derivados.
- Preservar nitidez adequada para visualização mobile e PDF.
- Evitar ampliação artificial de imagens pequenas.
- Utilizar WebP ou JPEG conforme compatibilidade com os renderizadores existentes.
- Não utilizar IA generativa para alterar fotografias pedagógicas.
- Não modificar os originais.
- Utilizar hashes para identificar duplicidades e permitir reexecução segura.
- Liberar recursos de memória após cada processamento.
- Registrar falhas de leitura e arquivos corrompidos.

Como configuração inicial, testar resolução máxima entre 1600 e 1920 pixels no lado maior e qualidade entre 82 e 88.

Esses valores são parâmetros iniciais, não limites obrigatórios. Validar qualidade visual e tamanho utilizando uma amostra local antes do processamento integral.

Medir o tamanho real dos derivados e estimar o consumo total antes de iniciar o lote.

Adotar margem operacional de armazenamento configurável, inicialmente de 2 GB livres em C:\. Interromper com segurança caso a previsão indique violação dessa margem.

Não criar múltiplas cópias intermediárias desnecessárias.

## 6. Adaptive Evidence Composition Engine — AECE

Preservar a composição pedagógica de cada módulo e implementar tratamento adaptativo para evidências ausentes.

Cenários:

A. Todas as fotografias disponíveis:
Utilizar a composição completa.

B. Apenas parte das fotografias disponíveis:
Redistribuir os elementos, valorizar as fotografias existentes e utilizar decoração temática nas áreas livres quando necessário.

C. Nenhuma fotografia disponível:
Utilizar composição predominantemente textual e decoração temática compatível com o projeto.

D. Fotografia obrigatória da capa ausente:
Utilizar uma composição decorativa neutra, sem inventar a aparência da criança.

Nunca fabricar evidências pedagógicas, atividades, fotografias de alunos ou registros de participação.

Não exibir marcadores técnicos de ausência de fotografia na experiência final dos responsáveis.

Manter as ausências identificáveis no dashboard administrativo.

Distinguir completude documental de prontidão visual para publicação.

## 7. Consolidação do Smart Layout

Auditar as pendências existentes e corrigir:

- Ordem lógica de título, subtítulo e conteúdo.
- Títulos e subtítulos em maiúsculas.
- Ajuste tipográfico automático quando necessário.
- Textos excedentes.
- Associação correta das fotografias e respectivas legendas.
- Distribuição dos campos individuais.
- Sobreposição indevida sobre objetos das artes-matrizes.
- Contraste insuficiente na interface.
- Bloqueio indevido da navegação entre módulos após salvar.
- Preservação dos templates já editados.

Não sobrescrever automaticamente templates existentes.

Utilizar o catálogo pedagógico como fonte de verdade para a composição.

Priorizar uma diagramação funcional, legível e ajustável manualmente.

## 8. Portfolio Studio e Portfolio Experience

Preservar a separação funcional aprovada na arquitetura V5.

Portfolio Studio:
Aplicação administrativa local existente, responsável por importação, revisão, templates, evidências, composição, homologação e exportação.

Portfolio Experience:
Experiência web individualizada, destinada aos responsáveis.

Reutilizar uma matriz visual compartilhada pelos 26 alunos, sem duplicar o código da interface para cada criança.

Preservar todos os requisitos V5 já aprovados:

- Long-scroll storytelling.
- Artes-matrizes existentes.
- Transições suaves entre módulos.
- Estética Low Poly 3D.
- Biblioteca temática diversificada de objetos decorativos.
- Animações ambientais.
- Aviões, balões, flores, folhas, borboletas e estrelas.
- Parallax e camadas independentes de profundidade.
- Sobreposições decorativas nas bordas das fotografias.
- Proteção da legibilidade.
- Variação controlada dos movimentos.
- Portal de entrada animado.
- Transição após autenticação.
- Lightbox.
- Revelação durante a rolagem.
- Barra de progresso.
- Tela de carregamento personalizada.
- Índice navegável.
- Mobile-first.
- Respeito a prefers-reduced-motion.
- Download do PDF individual.

Priorizar uma experiência fluida e leve, sem dependências desnecessárias ou efeitos que comprometam celulares de menor desempenho.

## 9. Segurança e preparação para Cloudflare

Preservar a arquitetura aprovada:

- Cloudflare Pages para a interface pública sem dados pessoais.
- Cloudflare Workers para autenticação e autorização.
- Cloudflare R2 privado para fotografias, dados individualizados e PDFs.
- QR Code único para a turma.
- 26 tokens individuais criptograficamente seguros.
- Validade mínima configurável de seis meses.
- Revogação e renovação dos tokens.
- Autorização no servidor para cada recurso privado.

Não incluir dados pessoais em bundles públicos, arquivos estáticos públicos, logs, URLs permanentes ou repositórios Git.

Implementar proteção contra tentativas automatizadas de autenticação e acesso indevido entre alunos.

Utilizar dados fictícios nos testes da infraestrutura.

Não realizar implantação real, criar recursos remotos pagos ou publicar fotografias.

Preparar um documento de handoff para o chat [CLOUD_INFRASTRUCTURE_HANDOFF], especificando:

- Recursos necessários.
- Configurações esperadas.
- Variáveis de ambiente.
- Contratos entre frontend, Worker e R2.
- Estimativas de armazenamento e tráfego.
- Procedimentos de implantação e homologação.
- Questões ainda pendentes.

Não registrar segredos reais nesse documento.

## 10. Produção dos 26 portfólios

Implementar ou consolidar uma operação em lote que permita:

1. Importar e reconciliar as evidências.
2. Revisar e aprovar associações.
3. Identificar pendências.
4. Gerar prévias individuais.
5. Validar a composição integral.
6. Gerar os 26 PDFs individuais.
7. Preparar os 26 conjuntos de dados privados para a matriz web compartilhada.

O lote deve apresentar progresso, persistência, recuperação após falhas e relatório de exceções.

Não bloquear toda a turma por uma única fotografia ausente.

Não considerar um portfólio homologado apenas porque foi gerado.

Manter os resultados reais em armazenamento local privado, fora do versionamento público.

## 11. Testes e autocorreção

Executar os testes existentes e acrescentar cobertura proporcional às funcionalidades implementadas.

Investigar as falhas anteriores de catálogo, persistência, observabilidade, interface e Playwright.

Não alterar expectativas dos testes apenas para obter aprovação artificial.

Validar:

- Preservação do banco existente.
- Importação idempotente.
- Associação correta de alunos.
- Tratamento de arquivos desconhecidos.
- Fotografias ausentes.
- Composição adaptativa.
- Geração de PDFs.
- Navegação mobile.
- Lightbox.
- Movimento reduzido.
- Autenticação simulada.
- Isolamento de dados entre alunos.
- Recuperação após interrupção.
- Limites de armazenamento.

Utilizar fixtures fictícias nos testes versionados.

Realizar piloto controlado antes do processamento integral.

Caso uma etapa dependa de aprovação humana, interromper somente a operação dependente e continuar as demais atividades independentes.

## 12. Technical Knowledge Codification Protocol — TKCP

Documentar os mecanismos técnicos relevantes em inglês, visando qualidade profissional do repositório.

Registrar, quando efetivamente implementados:

- Dynamic Interactive Portfolio Engine — DIPE.
- Evidence Reconciliation Engine — ERE.
- Adaptive Media Optimization — AMO.
- Adaptive Evidence Composition Engine — AECE.
- Smart Layout.
- Demais mecanismos tecnicamente relevantes.

Para cada mecanismo, documentar:

- Problema solucionado.
- Princípio de funcionamento.
- Arquitetura.
- Natureza da contribuição.
- Técnicas preexistentes utilizadas.
- Maturidade da implementação.
- Evidências de validação.
- Limitações.
- Possíveis linhas de pesquisa.

Não apresentar nomenclatura própria como prova de originalidade científica.

Preservar e complementar README.md e os documentos existentes em docs/.

Preparar proposta de incorporação permanente do TKCP ao Playbook central AIAD.

Incluir também a diretriz de que propostas de estruturas de diretórios devem vir acompanhadas dos comandos PowerShell seguros e idempotentes necessários à sua criação, com indicação explícita de quando devem ou não ser executados.

Não modificar silenciosamente o Playbook central nem outros projetos externos.

## 13. Feedback e encerramento — AIAD

Utilizar os mecanismos existentes de FEEDBACK_ATUAL e FEEDBACK_EVIDENCIAS, conforme o Playbook disponível.

Gerar um relatório consolidado contendo:

- Raiz real do projeto.
- Estado Git inicial e final.
- Espaço livre inicial e final.
- Quantidade de pastas de alunos identificadas.
- Quantidade de correspondências inequívocas e ambíguas.
- Quantidade de fotografias reconhecidas.
- Quantidade de fotografias não classificadas.
- Quantidade de fotografias otimizadas.
- Tamanho original e otimizado.
- Taxa de redução de armazenamento.
- Situação dos 26 alunos.
- Situação dos módulos pedagógicos.
- Quantidade de PDFs efetivamente gerados.
- Quantidade de portfólios efetivamente preparados.
- Resultado dos testes.
- Falhas corrigidas.
- Pendências reais.
- Arquivos modificados.
- Próxima ação humana necessária.
- Handoff para infraestrutura.
- Checkpoint Git local.

Sanitizar o relatório de retorno: não incluir nomes de crianças, fotografias, tokens, credenciais ou outros dados pessoais.

Ao finalizar, abrir a pasta FEEDBACK_ATUAL e indicar o caminho absoluto do relatório principal.

Utilizar os mecanismos de notificação sonora AIAD existentes, se disponíveis.

Não declarar conclusão operacional sem evidências verificáveis.

## 14. Ordem de prioridade

P0 — Segurança, preservação de dados e auditoria.
P1 — Reconciliação das fotografias e otimização.
P2 — Composição dos templates e tratamento de ausências.
P3 — Prévia integral e geração dos 26 PDFs.
P4 — Experiência web interativa e preparação da infraestrutura.
P5 — Documentação técnica e consolidação do TKCP.

Executar o máximo possível nesta sessão, com autonomia, testes e autocorreções.

Não ampliar o escopo para funcionalidades secundárias que atrasem a entrega.

Inicie agora pela auditoria do ambiente e do estado real do projeto.
```


### DEV-2026-008 - implementation and interim validation - 2026-12-09T21:31:05-03:00

Added `src/evidence_reconciliation.py`, `src/reconciliation_studio.py`, synthetic tests and ERE/AMO documentation. Integrated the existing Studio, preserved existing approvals/templates, added derivative-only layout regeneration controls and disk-reserve checks. Full automated validation: 93 passed/0 skipped, exit 0; focused final reconciliation check: 11 passed. Real inventory and 12-image pilot completed; import continues as Received. Formal approval explicitly requested separately, as required by the prompt. [Observed evidence and limitations](VALIDACAO.md#dev-2026-008). No commit or push has been performed for this request.


### DEV-2026-008 - formal batch approval authorization - 2026-12-09T21:32:54-03:00

Available user response: `1`, selected in the explicit question authorizing formal approval of the 458 unambiguous proposals only after validation. The question specified preservation of prior decisions and exclusion of two identity exceptions and unclassified files; the user selected the affirmative option. This is evidence-approval authorization, not permission to publish or push. Application of that authorization will be recorded after the operation. Personal source paths in the assistant question are omitted here.


### DEV-2026-008 - exceptional identity confirmation - 2026-12-09T21:34:14-03:00

Available user response: `1` to the explicit question confirming the two exceptional folder-to-student identities and authorizing import/formal approval of their recognized files after validation. Sanitized question: confirm folder `[IDENTITY_A_SHORT_NAME_OMITTED]` to existing student `[FULL_NAME_A_OMITTED]`, and folder `[FULL_NAME_B_OMITTED]` to existing student `[FULL_NAME_B_WITH_FINAL_EXTRA_CHARACTER_OMITTED]`; preserve stored names and keep unclassified files in review. These omissions remove child names. The user selected the affirmative option. This adds operator-confirmed identity provenance; it does not edit student names, classify unknown files or authorize public release. Application pending completion of the current importer to avoid concurrent plan writes.


### DEV-2026-008 - approved evidence production milestone - 2026-12-09T21:43:21-03:00

Both explicit user authorizations applied: 26 identities associated, 489 new formal evidence approvals and 3 existing approvals preserved. 155 unclassified source files remain excluded. Source media only read; optimized managed media deduplicated; 34 original templates and original business rows preserved. Current SQLite contains 457 unique photos and 492 evidence associations. Private portfolio generation is still in progress. [Actual results](VALIDACAO.md#dev-2026-008); no portfolio homologation, commit, push or deployment asserted.


### DEV-2026-008 - verified local delivery - 2026-12-09T22:14:03-03:00

IMPLEMENTADO: ERE/AMO, source-backed idempotence, explicit consolidated approvals, opt-in contrast-aware layout alternatives and private production. User's two affirmative replies applied to 489 new approvals/26 matched identities; 3 older approvals retained, unknown 155 files excluded. Final verified batch `f535f05103204294953d154a0784f812` has 26 private releases/PDFs, each 13 modules/pages, zero rendered geometric warnings; human approval remains false. Source templates/business rows preserved. Final MIME correction handles Windows missing WebP mappings. TESTADO: full 93 passed plus separately recorded directed checks; VALIDADO MANUALMENTE: no. PENDENTE: documentary/visual/pedagogical acceptance and cloud work; no public deployment/push. [Commands, real failures/corrections, files, base/tree and measured results](VALIDACAO.md#dev-2026-008). Current source changes are not a verified new Git commit until a separate checkpoint adendum. The next formal ID is DEV-2026-009, subject to complete scan on the next request.


- DEV-2026-008 final directed evidence registered 2026-12-09T22:14:33-03:00: 22 Experience/renderer/MIME regressions passed (30.93 s); 2 pixel-background/browser save/navigation checks passed (55.19 s). Original full 93-test run remains explicitly separate. Source-data integrity and 26 private release/PDF checks passed. No push/deployment.


### DEV-2026-008 - verified local Git checkpoint - 2026-12-09T22:16:25-03:00

APROVADO - commit `fc5981e957640f8121f060a195898cb94054e3c0` created at `2026-12-09T22:15:19-03:00`, containing the 23 reviewed code/configuration/test/documentation files on base `c1e90e0458d02a6471966ffced97e7c7e72f2ebf`. Working tree was clean immediately after commit; main was one commit ahead of the local origin/main reference. No push, remote publication or deployment performed. Private source evidence, original media, school/auth databases, credentials, portfolios and feedback remain ignored. This subsequent documentary record is consolidated separately to avoid a self-referential hash. Final local HEAD is recorded in the private feedback after that documentary checkpoint. The full 93-test run and later directed checks remain dated observations from the modified base, not tests rerun after the commit.


## DEV-2026-009

Registration: 2026-12-09T23:37:33.405664-03:00; origin: current user attachment, full available request below. No receipt time inferred. Objective: V5.2 artistic refinement, validated numerical access migration, 26 private portfolios/PDFs, TKCP and final homologation support. Preserve school records, original media/templates, existing credentials and earlier history. No real deployment or private Git publication. Acceptance: observed synthetic security/browser/rendering checks, 26 verified private releases, honest visual limitations, safe local checkpoint. Base 44b7438534434dfedd9b86894dacaf287a4d4ed6; initial clean main, two unpublished commits. [Validation](VALIDACAO.md#dev-2026-009).

```text
# AIAD MASTER DEVELOPMENT PROMPT
# V5.2 — Premium Artistic Experience & Final Homologation
## Dynamic Interactive Portfolio Engine — DIPE

Act as a senior multidisciplinary engineering team combining software architecture, creative front-end engineering, premium children's editorial design, technical art direction, motion design, computational typography, information security and quality assurance.

This intervention supersedes V5.1 and preserves every previously approved V5 requirement.

The objective is to deliver all 26 individual pedagogical portfolios through a shared dynamic matrix, with a premium artistic experience, secure individual access and downloadable PDFs.

The final product must feel like an immersive interactive children's book, not a conventional school report decorated with small icons.

Prioritize operational delivery without sacrificing the approved artistic direction.

## 01 — Repository audit and preservation

Follow the AIAD Daily Checkpoint Protocol.

- Confirm the actual repository root. Do not assume the previous directory name remains valid.
- Verify repository identity, branch, remote, Git author, HEAD and working tree.
- Identify unpublished legitimate validated changes.
- Preserve the existing Python Portfolio Studio, SQLite database, approved evidence, templates, photographs, individual mappings and access decisions.
- Preserve the evidence reconciliation already performed.
- Do not repeat bulk imports unnecessarily.
- Check available disk space and avoid unnecessary duplication of photographs.
- Back up affected persistent data before migrations.
- Never overwrite or delete original photographs.
- Maintain resumable execution checkpoints.
- Audit tracked files, staged files and relevant repository history for personal information, photographs, credentials and private outputs.
- Do not publish private data.
- Do not deploy to real cloud infrastructure.

## 02 — Preserve the complete V5 architecture

Maintain:

- A single reusable dynamic portfolio matrix serving 26 students.
- Portfolio Studio for private administration and pedagogical validation.
- Portfolio Experience for the interactive family-facing experience.
- Both subsystems integrated into the same repository.
- Existing Python and SQLite foundations.
- All catalog modules, including opening, pedagogical projects, individual synthesis and closing.
- Existing background artworks.
- Long-scroll storytelling.
- Individual PDF download.
- Shared classroom QR Code.
- Individual access authorization.
- Cloudflare Pages, Workers and private R2 deployment architecture.
- Local simulation and synthetic test fixtures.
- Mobile-first responsive design.
- Reading progress indicator.
- Navigable project index.
- Personalized loading experience.
- Reduced-motion support.
- Batch generation and validation for all 26 students.

Do not rebuild the entire system unnecessarily.

## 03 — Premium artistic direction

The highest-priority refinement is visual quality.

Use existing premium Low Poly 3D paper-craft artworks as the authoritative aesthetic reference.

Preserve:

- Realistic paper material appearance.
- Faceted three-dimensional geometry.
- Warm cinematic illumination.
- Volumetric shadows.
- Coherent color palettes.
- Visual depth.
- Playful but sophisticated children's editorial composition.

Avoid:

- Generic corporate visual language.
- Flat icon-only decoration.
- Tiny nearly invisible moving objects.
- Excessively subtle motion.
- Generic geometric placeholders presented as finished artwork.
- Abrupt section boundaries.
- White rectangular text backgrounds.
- Excessive empty spaces.
- Visually repetitive animations.

The intended audience includes children, parents, guardians and pedagogical professionals.

Maintain an elegant balance between childhood expressiveness and professional visual quality.

## 04 — Premium decorative asset pipeline

Expand the existing Low Poly Environmental Animation Engine (LEAE).

Create a reusable asset registry supporting:

- Transparent WebP and PNG.
- Layered SVG when visually appropriate.
- Articulated sprites.
- Independently animated object parts.
- Multiple color variants.
- Theme-specific objects.
- Static equivalents for PDF rendering.
- Explicit asset provenance and licensing.

Include:

- Multicolored pinwheels with independently rotating blades.
- Hummingbirds with articulated wings.
- Butterflies with articulated wings.
- Bees.
- Flowers releasing petals.
- Swaying grass and vegetation.
- Floating leaves.
- Paper airplanes.
- Balloons.
- Clouds.
- Rotating sun.
- Stars.
- Books, pencils and other relevant educational objects.

Objects must resemble the artistic quality of the existing background artwork.

Do not treat basic polygonal SVG shapes as sufficient artistic completion.

Use existing high-quality assets where appropriate and legally permitted.

If premium assets cannot be generated with available tools, implement the complete asset integration pipeline and create an ART_ASSET_REQUESTS.md manifest.

For every missing premium asset, specify:

- Stable asset identifier.
- Theme and visual purpose.
- Detailed generation prompt.
- Transparent background requirements.
- Recommended dimensions.
- Required independent layers.
- Rotation pivot or articulation points.
- Color variants.
- Animation behavior.
- Intended placement.
- PDF fallback.
- Priority.

Do not introduce mandatory paid image-generation dependencies.

Do not use real student photographs as image-generation inputs.

Allow premium assets to be replaced or added without changing animation logic.

Report honestly when a visual asset is only a provisional placeholder.

## 05 — Cinematic environmental animation

Implement expressive, clearly perceptible animation.

Use responsive object sizes, including selected foreground objects occupying approximately 15–30% of viewport width when composition permits.

Suggested initial motion ranges:

- Pinwheel rotation: 1–2.5 seconds.
- Butterfly wing movement: 0.2–0.5 seconds.
- Hummingbird movement and hovering: 2–5 seconds.
- Bee traversal: 3–6 seconds.
- Paper airplane traversal: 3–6 seconds.
- Flower movement and petal emission: 2–4 seconds.
- Grass movement: 1.5–3 seconds.
- Balloon movement: 5–10 seconds.
- Sun rotation: 12–25 seconds.

Treat these as configurable art-direction starting points.

Provide meaningful movement amplitude across visible portions of the viewport.

Implement independent compositing layers:

1. Original background artwork.
2. Environmental background objects.
3. Pedagogical content and photographs.
4. Foreground decorative objects.
5. Interactive controls and overlays.

Support parallax, perspective, object rotation, scaling, articulated movement and controlled foreground occlusion.

Allow selected objects to cross photograph borders and partially overlap photographs.

Protect faces, essential evidence, text and interactive controls.

Prevent decorative objects from intercepting pointer events.

Use thematic asset selection, deterministic variation where useful, randomized animation phases and anti-repetition rules.

Avoid excessive simultaneous movement and flashing.

Suspend offscreen animations using IntersectionObserver or equivalent.

Pause or simplify animations when the browser tab is hidden.

Respect prefers-reduced-motion and the existing manual reduced-motion control.

Maintain performance on ordinary mobile devices.

## 06 — Animated entry portal

Redesign the current authentication portal.

It must be more expressive, colorful and clearly associated with early-childhood education.

Replace the current predominantly abstract geometric atmosphere with recognizable premium Low Poly 3D educational objects.

Include larger visible objects, faster movements, layered depth and a polished visual composition.

Preserve accessibility and clear access instructions.

Implement a memorable animated transition after successful authentication.

Provide a personalized loading experience without unnecessary artificial waiting.

## 07 — Simplified numerical access

The existing long alphanumeric access tokens are unsuitable for the intended audience.

Implement a user-facing six-digit numeric access code as the preferred default.

Preserve the shared classroom QR Code.

Separate human-facing access codes from internal high-entropy credentials.

Requirements:

- Numeric-only input.
- Preserve leading zeros.
- Mobile numeric keyboard.
- Paste support.
- Accessible labels.
- Clear authentication feedback.
- Unique codes among active students.
- Cryptographically secure generation.
- Minimum six-month configurable validity.
- Renewal and revocation.
- Secure server-side session issuance.
- Server-side authorization for every private resource.
- No exposure of internal tokens in client source or public files.

Implement protection against online guessing:

- Server-side rate limiting.
- Progressive throttling.
- Appropriate bot protection.
- Generic authentication failure responses.
- Abuse monitoring without logging credentials.
- Secure session cookies and expiration.
- Protection against student enumeration.

Do not rely solely on per-IP rate limiting.

Do not treat six-digit codes as equivalent to high-entropy secrets.

Do not enable four-digit codes as the sole public authentication credential.

If the existing infrastructure cannot provide adequate protection, retain secure existing authentication until the issue is resolved.

Prepare a safe migration strategy that preserves existing access credentials until the replacement is validated.

Generate private local access-code distribution records only after validating the implementation.

Never commit these records to GitHub.

Do not invalidate existing credentials unnecessarily.

## 08 — Adaptive Typography Contrast Engine (ATCE)

Eliminate white, cream or opaque rectangular text backgrounds from the portfolio narrative.

Apply this requirement to both web and PDF rendering.

Analyze the actual artwork beneath text regions.

Implement adaptive contrast using local luminance analysis and suitable contrast calculations.

Prefer a coherent text color per line or text block rather than arbitrary character-by-character color changes.

Use dark warm tones on light backgrounds and light cream tones on dark backgrounds.

When contrast remains insufficient:

1. Reposition the text where feasible.
2. Apply a subtle typographic shadow or outline.
3. Apply localized soft luminosity treatment only as a last resort.

Do not reintroduce visible rectangular caption backgrounds.

Target WCAG contrast guidance of 4.5:1 for normal text and 3:1 for large text where applicable.

Validate contrast over textured and heterogeneous backgrounds, not merely average background color.

Keep accessibility controls and authentication inputs exempt from the prohibition on rectangular narrative text backgrounds.

## 09 — Premium typography system

Replace excessively formal typography.

Preferred font pairing:

- Main titles: Fredoka SemiBold.
- Subtitles: Fredoka Medium.
- Pedagogical narrative: Nunito Regular.
- Photograph captions: Nunito SemiBold.
- Selected literary closing phrases: Bree Serif.

Baloo 2 may be evaluated as an alternative display font.

Avoid Comic Sans.

Use appropriately licensed fonts, bundled locally with license notices.

Ensure Portuguese accents and required Unicode glyph coverage.

Increase the visual prominence of titles and subtitles.

Use responsive typography and maintain clear hierarchy.

Titles and subtitles must always be uppercase.

Main title must precede subtitle and introductory narrative.

Preserve the pedagogical text without silently changing its meaning.

Prevent clipping, overflow, excessive shrinking and collisions with artwork.

Use readable body text on mobile, preferably around 16 CSS pixels or larger where composition allows.

Maintain appropriate line spacing and text width.

Correct unsupported decorative characters and square replacement glyphs.

Do not remove meaningful Portuguese characters.

Use graphical decorative assets instead of unsupported emoji where appropriate.

## 10 — Cinematic Narrative Transition System (CNTS)

Substantially improve the current nearly imperceptible project transitions.

Preserve the existing background artworks.

Create continuous long-scroll storytelling without abrupt visual divisions.

Use:

- Chromatic continuity.
- Soft gradient blending.
- Layered transitional objects.
- Scroll-linked reveal effects.
- Environmental objects crossing module boundaries.
- Appropriate parallax.
- Controlled narrative pacing.

Transitions should begin within the visible lower-middle portion of the viewport, not only at its bottom edge.

Use an initial transition extent of approximately 35–60% of viewport height, adapting to module geometry.

Avoid narrow transition strips and excessively fast disappearance.

Do not crop decorative objects horizontally at module boundaries in a visually disruptive manner.

Preserve meaningful artwork and avoid blending important photographs or text.

Do not force users to wait for animations before continuing to scroll.

Preserve a continuous reading experience with reduced motion enabled.

## 11 — Smart Layout corrections

Audit the existing Smart Layout implementation.

Correct all unresolved layout defects:

- Main title appearing below introductory text.
- Incorrect title/subtitle ordering.
- Title overflow.
- Missing photographic regions.
- Missing captions.
- Text placed over visually unsuitable background regions.
- Excessive empty spaces.
- Incorrect module ordering.
- Template navigation requiring unnecessary page reloads.

Preserve existing manually approved layouts.

Do not overwrite approved templates automatically without a safe revision strategy.

Ensure automatic layout generation includes all pedagogically required fields from the authoritative catalog.

Use constraints for visual hierarchy, typography, artwork avoidance, spacing and evidence placement.

## 12 — Adaptive Evidence Composition Engine (AECE)

Recompose each module according to actual approved evidence availability.

For complete evidence:

- Preserve intended photographic composition.

For partial evidence:

- Rebalance remaining photographs.
- Increase their prominence where appropriate.
- Integrate thematic animated decoration.
- Remove captions belonging exclusively to absent photographs.

For zero evidence:

- Preserve authorized general pedagogical narrative.
- Use a rich thematic illustrated composition.
- Fill excessive empty areas with relevant animated decorative assets.
- Adapt module height when necessary.
- Avoid empty frames and missing-image warnings in the family-facing experience.

For modules with multiple photographs:

- Maintain all approved required evidence.
- Support the actual catalog quantities rather than assuming two photographs per project.

Never fabricate photographic evidence or individual pedagogical achievements.

Do not count decorative assets as evidence.

Preserve missing-evidence status in Portfolio Studio.

Distinguish pedagogical completeness from visual publication readiness.

## 13 — Premium photograph interaction

Replace the current simplified isolated-arrow interaction with direct photograph interaction.

Implement Shared Element Transition or equivalent animated expansion.

Include:

- Direct click or touch.
- Smooth expansion from original position.
- Background dimming.
- Full-screen or near-full-screen lightbox.
- Previous and next navigation within the project.
- Touch gestures where supported.
- Zoom and pan.
- Keyboard navigation.
- Escape to close.
- Accessible focus management.
- Restoration of scroll position.
- Smooth animated return.
- Reduced-motion compatibility.

Preserve image proportions and avoid unintended cropping.

Ensure foreground objects do not interfere with photo interaction.

## 14 — Individual PDF generation and download

Audit and correct the complete PDF pipeline.

The user has now observed a generated PDF containing 13 pages. Do not assume that all individual PDFs or browser downloads are therefore validated.

Verify:

- PDF generation.
- Student identity.
- File existence.
- Correct authorization.
- HTTP response.
- Content-Type.
- Content-Disposition.
- Actual browser download.
- PDF readability.
- Embedded font support.
- Portuguese characters.
- Visual completeness.

Apply the same typography, contrast and artistic improvements to PDF rendering.

Eliminate rectangular text backgrounds.

Correct clipped titles, misplaced text and unsupported glyphs.

Use static premium decorative assets in place of animated objects.

Preserve the long-scroll visual identity where technically feasible.

Retain a compatible paginated PDF fallback.

Generate and validate all 26 PDFs locally.

Avoid generating PDFs repeatedly on each request.

Optimize file size while maintaining appropriate photographic quality.

## 15 — Security and infrastructure boundary

Preserve the approved Cloudflare Pages, Workers and private R2 architecture.

Keep personal information, photographs, SQLite data, PDFs, credentials and private manifests outside public GitHub content.

Enforce authorization for every private photograph, PDF and student-specific response.

Prevent cross-student access through modified identifiers.

Do not expose a public list of students.

Do not rely on obscurity of URLs as authorization.

Do not deploy or upload real student data.

Prepare an infrastructure handoff document identifying:

- Required bindings.
- Private storage configuration.
- Session secrets.
- Rate-limiting requirements.
- Bot protection.
- Cache policies.
- Token expiration and revocation.
- Domain configuration dependencies.
- Expected storage and bandwidth.
- Free-tier considerations and potential paid dependencies.

Clearly identify actions requiring coordination with the dedicated infrastructure chat.

## 16 — Technical Knowledge Codification Protocol (TKCP)

The user has explicitly authorized permanent incorporation of TKCP into the central AIAD Playbook.

Locate and verify the actual central Playbook and Protocol Registry.

Back up the affected documentation.

Incorporate TKCP without removing existing methodology.

Document each relevant technical mechanism using:

- Technical name.
- Acronym.
- Problem statement.
- Technical foundations.
- Architecture.
- Implementation details.
- Nature of contribution.
- Maturity.
- Validation evidence.
- Known limitations.
- Potential research directions.
- Relevant references where verified.

Register:

- Dynamic Interactive Portfolio Engine — DIPE.
- Adaptive Evidence Composition Engine — AECE.
- Low Poly Environmental Animation Engine — LEAE.
- Adaptive Typography Contrast Engine — ATCE.
- Cinematic Narrative Transition System — CNTS.
- Other relevant existing mechanisms.

Distinguish established techniques, adapted techniques, composite mechanisms and original contribution candidates.

Never claim scientific novelty without adequate research and validation.

Maintain professional project documentation in English.

Follow the approved directory-structure protocol: whenever proposing a directory tree, provide a safe, idempotent PowerShell command block that creates the structure without overwriting existing files.

Clearly state whether such commands have already been executed.

If the central Playbook cannot be located safely, produce the complete proposed update and report the blocker instead of creating a competing central Playbook.

## 17 — Automated validation and autocorrection

Run baseline tests before changes.

Distinguish existing failures from regressions.

Use pytest, Playwright and existing project test infrastructure.

Validate:

- All 26 student identities.
- All catalog modules.
- Data preservation.
- Numerical authentication.
- Invalid, expired and revoked credentials.
- Authentication abuse protection.
- Cross-student access isolation.
- Mobile and desktop responsiveness.
- Viewports of 360, 390, 768 and 1440 pixels.
- Typography hierarchy.
- Uppercase titles and subtitles.
- Text contrast.
- Absence of unintended opaque text backgrounds.
- Unicode support.
- No unintended horizontal scrolling.
- Smart Layout.
- Missing-evidence scenarios.
- Animation visibility and lifecycle.
- Reduced-motion behavior.
- Photo lightbox.
- Narrative transitions.
- Actual browser PDF downloads.
- All 26 generated PDFs.
- Public repository privacy.

Use synthetic fixtures for automated screenshots and public documentation.

Produce a synthetic visual review gallery for human art-direction approval.

Automated tests cannot certify premium artistic quality. Report visual limitations honestly.

Automatically correct detected defects where safe.

Do not weaken tests merely to obtain passing results.

## 18 — Delivery and Git checkpoint

Prioritize the delivery of the 26 portfolios.

Do not block operational completion on unlimited artistic experimentation.

Maintain resumable checkpoints to protect against interruptions or Codex allowance exhaustion.

Produce a consolidated sanitized report:

V5_2_EXECUTION_REPORT.md

Include:

- Actual repository root.
- Git identity and checkpoint.
- Implemented requirements.
- Files created and modified.
- Baseline and final test results.
- Student coverage out of 26.
- PDF generation coverage out of 26.
- Evidence reconciliation status.
- Adaptive composition validation.
- Authentication migration status.
- Security limitations.
- Artistic asset inventory.
- Missing premium asset requests.
- Synthetic visual review outputs.
- TKCP Playbook update status.
- Infrastructure handoff requirements.
- Exact commands for launching Portfolio Studio and Portfolio Experience.
- Exact private local output paths.
- Remaining blockers.
- Human homologation steps.

Follow the AIAD feedback-directory protocol.

Keep sanitized requested feedback artifacts in FEEDBACK_ATUAL.

Preserve private student outputs outside that feedback package.

Open the feedback directory at completion.

Perform a final safe Git checkpoint after auditing staged content.

Do not publish personal data or credentials.

Do not perform real deployment before explicit homologation.

Execute implementation, testing and safe autocorrections rather than returning only a development plan.

Preserve every previously approved V5 requirement.
```


### DEV-2026-009 - implementation checkpoint - 2026-12-10T00:30:51.781369-03:00

Implemented local V5.2 code, fourteen generated transparent art composites, licensed fonts, safe numeric migration retaining old credentials, contrast/presentation/lightbox/PDF refinements and centrally authorized TKCP adoption. Source-rigged wing/petal/blade assets remain explicitly requested. Baseline 94 passed/1 skipped; full modified-tree run 99 passed/1 skipped; final V5.2 directed run 9 passed. Private production currently 25/26; final output/browser verification pending. Automatic review rejected existing 8787 process replacement under the earlier no-interruption restriction; separate 8789 instance verified. [Observed failures/corrections, commands, preservation, privacy and limitations](VALIDACAO.md#dev-2026-009). No commit/push/deployment asserted.


### DEV-2026-009 - final verified local delivery - 2026-12-10T00:40:01.399861-03:00

26/26 new releases/PDFs locally activated after full inventory/current-input/identity validation; all 26 numeric logins and actual browser downloads verified independently of file generation, including all 338 PDF pages and fonts. 492 approved photo associations preserved. Fourteen generated transparent asset types and a registry-controlled layer contract delivered; source rigs and human art acceptance remain pending. Full 99 passed/1 skipped and later directed 45/29/9/2-pass checks remain separate observations. Central TKCP adoption/backups/manifest verified. Existing 8787 server preserved after automatic restart rejection; separate V5.2 serves on 8789. [Evidence, real harness/layout corrections and limitations](VALIDACAO.md#dev-2026-009). No push/deployment or new Git commit claimed until subsequent verification.


## DEV-2026-010

Registration: 2026-12-10T15:29:56.266765-03:00. Origin: user-provided V5.3 attachment; accompanying message: `#`. Full available request below. No personal content or private paths occur in the attachment. Objective and acceptance criteria: implement and validate the attached artistic upgrade, preserving existing V5?V5.2 behavior, data and original documents. Base `44b7438534434dfedd9b86894dacaf287a4d4ed6`; initially modified V5.2 tree, including untracked art/fonts/source/tests/docs, preserved. [Validation](VALIDACAO.md#dev-2026-010). Request authorizes a safe audited local checkpoint, no push or deployment.

```text
# AIAD — V5.3
# ARTISTIC IMMERSION & MOTION CHOREOGRAPHY UPGRADE

## 1. MISSÃO

Elevar substancialmente a qualidade artística, a riqueza visual e a dinâmica cinética do Dynamic Interactive Portfolio Engine.

Atue simultaneamente como engenheiro de software sênior, diretor de arte infantil, motion designer, especialista em Low Poly 3D, UX designer e engenheiro de performance web.

Preserve integralmente os requisitos anteriormente aprovados das arquiteturas V5, V5.1 e V5.2.

A prioridade deste ciclo é a homologação artística dos 26 portfólios.

## 2. AUDITORIA E SEGURANÇA INICIAL

- Confirme a raiz real do projeto, branch, remote, identidade Git e estado dos arquivos.
- Execute o Daily Checkpoint Protocol do AIAD.
- Preserve dados, SQLite, fotografias, templates, PDFs, credenciais e decisões pedagógicas existentes.
- Audite o espaço disponível antes de gerar novos arquivos.
- Não duplique desnecessariamente as fotografias originais.
- Não publique dados pessoais, credenciais, relatórios privados ou portfólios individuais.
- Não realize implantação real na Cloudflare.

## 3. DIREÇÃO ARTÍSTICA

Utilize a tela de autenticação atualmente aprovada pelo proprietário como referência mínima de riqueza visual e dinâmica.

Preserve sua composição e funcionamento.

Audite os 14 tipos de objetos artísticos anteriormente registrados e verifique quais estão efetivamente disponíveis, carregados e visíveis na experiência.

Não confunda existência de arquivo com integração funcional.

Aprimore ou substitua objetos visualmente inferiores.

Utilize a skill imagegen, quando disponível, para produzir objetos originais transparentes de alta qualidade.

Priorize:

- Low Poly 3D genuinamente convincente.
- Faces poligonais bem definidas.
- Volumetria.
- Texturas de papel.
- Sombras e profundidade.
- Cores vivas e harmoniosas.
- Compatibilidade com as artes-matrizes existentes.
- Silhuetas reconhecíveis.
- Acabamento infantil premium.

Não utilize emojis, ícones genéricos ou polígonos rudimentares como substitutos definitivos de objetos artísticos complexos.

Não envie fotografias de alunos a serviços externos de geração de imagens.

## 4. BIBLIOTECA ARTÍSTICA EXPANDIDA

Preserve e aprimore os objetos existentes.

Acrescente, quando ainda não disponíveis:

- Cataventos coloridos.
- Borboletas.
- Beija-flores.
- Joaninhas.
- Abelhas.
- Flores e pétalas.
- Vegetação.
- Balões.
- Nuvens.
- Aviões de papel.
- Sol.
- Estrelas.
- Folhas.
- Lápis.
- Giz de cera.
- Livros com páginas articuladas.
- Letras e números decorativos.
- Materiais escolares.
- Elementos científicos, como tubos de ensaio, lupas e microscópios.
- Foguetes.
- Regadores e elementos naturais.
- Confetes.

Crie variantes cromáticas e dimensionais reutilizáveis.

Mantenha um manifesto dos assets, incluindo tipo, origem, dimensões, transparência, comportamento, contexto pedagógico e status de validação.

## 5. DYNAMIC ARTISTIC CHOREOGRAPHY ENGINE — DACE

Implemente comportamentos específicos por espécie de objeto.

Não limite as animações a simples deslocamentos horizontais ou oscilações repetitivas.

Implemente:

- Cataventos com rotação contínua e velocidade variável.
- Borboletas com batimento de asas e trajetórias sinuosas.
- Beija-flores com batimento rápido, voo irregular e pausas.
- Joaninhas com caminhada e, quando viável, abertura de asas.
- Abelhas com travessias e pequenos movimentos circulares.
- Livros com passagem visual de páginas.
- Giz de cera com deslocamento e geração de rastro colorido sincronizado.
- Flores com balanço e desprendimento de pétalas.
- Vegetação reagindo ao vento.
- Aviões com inclinação, profundidade e travessia.
- Balões ascendentes.
- Nuvens com deslocamento ambiental.
- Sol com rotação ou pulsação luminosa.
- Estrelas com brilho e movimentos suaves.

Quando necessário, utilize spritesheets, componentes gráficos articulados, máscaras, transformações CSS, SVG animado, Web Animations API ou Canvas.

Uma imagem estática de um livro não é suficiente para demonstrar passagem de páginas. Utilize camadas ou quadros de animação apropriados.

Selecione a implementação mais simples que alcance qualidade visual convincente.

## 6. DENSIDADE E VARIEDADE ARTÍSTICA

Cada módulo narrativo deverá possuir pelo menos três objetos animados distintos, perceptíveis em condições normais de visualização, exceto quando o visitante optar por movimento reduzido.

A tela de autenticação aprovada estabelece a referência mínima de presença visual.

Utilize tamanhos maiores, velocidades mais perceptíveis e trajetórias mais amplas que as atualmente observadas.

Evite que todos os objetos apresentem o mesmo comportamento.

Distribua movimentos em diferentes momentos e regiões da tela.

Utilize diversidade temática, variação controlada e seleção determinística por módulo.

Permita que determinados objetos atravessem a tela e passem temporariamente sobre as bordas das fotografias.

Não comprometa a leitura, a identificação das crianças, os controles interativos ou a navegação.

## 7. ADAPTIVE DECORATIVE COMPOSITION — ADC

Corrija a existência de módulos com grandes espaços vazios decorrentes da ausência de fotografias.

Trate explicitamente:

- Todas as evidências disponíveis.
- Uma evidência ausente.
- Múltiplas evidências ausentes.
- Nenhuma evidência fotográfica disponível.

Reorganize a composição conforme o cenário.

Quando houver ausência de evidências, utilize objetos artísticos temáticos de maior escala, movimentos amplos e composições decorativas que aproveitem efetivamente a região disponível.

Não deixe espaços reservados vazios, placeholders técnicos ou legendas órfãs.

Não fabrique evidências pedagógicas, fotografias de crianças ou relatos individuais não comprovados.

Preserve a distinção semântica entre decoração e evidência.

Valide especialmente o projeto SEMENTES QUE VIAJAM EM FAMÍLIA e os demais módulos sem fotografias.

## 8. SCROLL-TRIGGERED CELEBRATION SEQUENCE

Implemente uma sequência comemorativa no encerramento do portfólio.

Inclua:

- Balões subindo pela tela.
- Chuva de confetes.
- Estrelas e elementos comemorativos.
- Movimento em diferentes profundidades.
- Entrada coordenada ao alcançar a seção final.

Evite disparos repetitivos excessivos.

Permita reprodução novamente quando apropriado.

Respeite movimento reduzido.

## 9. INTERACTIVE ARTISTIC LAYER EDITOR — IALE

Audite os controles artísticos existentes no Portfolio Studio.

Implemente ou complete uma aba Camada artística integrada ao editor atual.

Permita:

- Visualizar a biblioteca de objetos.
- Inserir e remover objetos.
- Arrastar e posicionar.
- Redimensionar.
- Configurar velocidade.
- Selecionar comportamento.
- Configurar trajetória, amplitude e atraso.
- Definir profundidade e ordem de sobreposição.
- Configurar rotação, opacidade e variação cromática quando aplicável.
- Visualizar a animação.
- Restaurar configurações automáticas.
- Salvar configurações persistentes.

Reutilize o sistema de templates e persistência existente.

As alterações na matriz devem beneficiar os 26 portfólios sem exigir edição individual.

Forneça configurações automáticas de qualidade para todos os módulos. Não condicione a entrega à configuração manual de dezenas de objetos.

Priorize os controles essenciais e não reconstrua o editor inteiro.

## 10. PERFORMANCE E ACESSIBILIDADE

Preserve mobile-first, lightbox, navegação, barra de leitura, carregamento, transições e download de PDF.

Utilize IntersectionObserver ou mecanismo equivalente para suspender animações fora da área visível.

Suspenda animações desnecessárias quando a aba estiver oculta.

Respeite prefers-reduced-motion e o controle manual de movimento reduzido.

Evite animações que bloqueiem cliques, prejudiquem a legibilidade ou causem deslocamentos inesperados do layout.

Otimize assets, memória, carregamento e composição gráfica.

Preserve a qualidade visual em dispositivos móveis intermediários.

## 11. FORMATO DAS CHAVES INDIVIDUAIS

O proprietário solicitou códigos numéricos de seis dígitos correspondentes ao formato DDMMAA da data de nascimento.

Exemplo fictício: 24/07/1987 → 240787.

Preserve zeros iniciais.

Audite localmente a disponibilidade e confiabilidade das datas de nascimento.

Não invente datas ausentes.

Detecte colisões entre códigos.

Implemente e valide esse formato em ambiente local de homologação.

Não substitua irreversivelmente as credenciais existentes.

Não utilize a data de nascimento como única credencial de acesso em produção.

Prepare uma solução de acesso individual seguro que preserve a experiência simplificada de digitação dos seis números.

Documente as alternativas de segurança e as pendências para decisão do proprietário e do chat de infraestrutura.

Não exponha datas de nascimento, códigos reais ou credenciais nos relatórios enviados ao ChatGPT ou no GitHub.

## 12. TKCP — DOCUMENTAÇÃO TÉCNICA

Registre em inglês os mecanismos:

- Dynamic Artistic Choreography Engine — DACE.
- Adaptive Decorative Composition — ADC.
- Interactive Artistic Layer Editor — IALE.
- Scroll-Triggered Celebration Sequence.

Classifique-os como mecanismos internos de engenharia, identificando técnicas conhecidas, adaptações, integrações e eventuais contribuições próprias.

Não reivindique inovação científica sem evidências.

Documente arquitetura, testes, limitações, maturidade e possíveis linhas de pesquisa.

O proprietário já autorizou a incorporação permanente do TKCP ao Playbook AIAD.

Verifique se essa incorporação foi efetivamente realizada. Caso contrário, prepare a atualização correspondente, preservando os protocolos existentes e registrando a localização do documento atualizado.

## 13. VALIDAÇÃO E AUTOCORREÇÃO

Execute testes automatizados e validação Playwright.

Utilize dados fictícios para testes compartilháveis.

Valide:

- Carregamento dos assets.
- Ausência de imagens quebradas.
- Pelo menos três objetos animados distintos por módulo.
- Movimento efetivo e perceptível.
- Diferentes comportamentos cinéticos.
- Composição sem fotografias.
- Funcionamento da camada artística.
- Persistência das configurações.
- Ausência de regressões nos templates.
- Lightbox.
- Movimento reduzido.
- Compatibilidade mobile e desktop.
- Encerramento comemorativo.
- Autenticação local.
- Preservação dos PDFs e dados existentes.

Percorra os 26 portfólios localmente, verificando cobertura e exceções.

Não considere testes técnicos como substitutos da homologação artística humana.

Corrija autonomamente os problemas encontrados.

## 14. FINALIZAÇÃO E FEEDBACK

Inicie o Portfolio Experience utilizando o inicializador correto.

Confirme que o servidor entrega a interface HTML funcional e não um JSON vazio.

Abra automaticamente a experiência no navegador.

Disponibilize uma forma de acesso local fictícia para homologação, sem expor credenciais reais.

Gere exclusivamente os artefatos deste ciclo em FEEDBACK_ATUAL:

- V5_3_ARTISTIC_EXECUTION_REPORT.md
- V5_3_ARTISTIC_VALIDATION.md

Inclua no relatório:

- Estado inicial e final do Git.
- Quantidade de assets disponíveis e efetivamente utilizados.
- Objetos animados por módulo.
- Cobertura dos 26 portfólios.
- Tratamento de fotografias ausentes.
- Funcionalidades disponíveis no editor artístico.
- Testes aprovados, falhas e limitações.
- Situação das chaves DDMMAA.
- Estado do TKCP no Playbook.
- Pendências para homologação e infraestrutura.
- Comandos exatos de inicialização.

Realize checkpoint seguro conforme AIAD, somente com arquivos auditados e sem informações pessoais.

Abra automaticamente a pasta FEEDBACK_ATUAL e selecione o relatório principal.

Não realize implantação real.

Não encerre apenas com uma descrição das melhorias: implemente, execute, valide e disponibilize a experiência funcional para homologação artística.
```

Implementation and verification pending.


### DEV-2026-010 - implementation checkpoint - 2026-12-10T16:11:27.671701-03:00

Implemented shared DACE/ADC defaults, 21 transparent asset types (seven new built-in imagegen subjects), three distinct objects per module, species motion, turning book pages, synchronized crayon trail, bounded closing celebration and the existing Studio artistic tab. Versioned template settings apply across all 26 authorized releases without rewriting originals/PDFs. Operational browser coverage: 26 portfolios / 338 modules / 21 used asset types, no student screenshots. Verified 515 original file hashes, exact 11-table school database equality and unchanged operational token/code rows. The private roster provides 26 matching identities/valid dates; one DDMMAA collision affects two records. Twenty-four unique isolated pilot codes passed normal HTTP authentication; the two colliding records are withheld. Source authority beyond roster correspondence is not independently certified. Central TKCP already present and manifest-verified; no external update required.

Baseline persistent run: 104 passed / 575.42 s. First modified persistent run: REPROVADO, 104 passed and four Studio browser failures / 1059.39 s. Native tab rerender retained duplicate component controls; old hosts now cancel callbacks and retire controls on replacement, and the original editor is rendered before the artistic tab. Focused original editor browser suite then APROVADO, four passed / 283.40 s. Actual synthetic Studio browser insertion/speed/revision-save/restore also APROVADO. Final full persistent run is pending; do not infer its outcome from these observations. [Validation evidence and limits](VALIDACAO.md#dev-2026-010).

Base `44b7438534434dfedd9b86894dacaf287a4d4ed6`, modified tree with preserved V5.2 changes and new V5.3 files. IMPLEMENTADO: partial (local artistic mechanisms yes; independent anatomy rigs, unrestricted photographic crossings and family-context collision handling pending). TESTADO: yes, final persistent regression pending. VALIDADO MANUALMENTE: no human artistic acceptance. PENDENTE: final regression, safe local checkpoint, human 26-portfolio acceptance and physical mobile performance. BLOQUEADO: two colliding DDMMAA-only selections; production access requires independent authorization context/infrastructure. No commit, push or deployment claimed at this checkpoint.


### DEV-2026-010 - lifecycle and precise-positioning refinement - 2026-12-10T16:20:49.690145-03:00

Second modified persistent suite: 106 passed / two failures, 587.74 s. Kept original region-editor tree and appended artistic tabs independently; new insertions/pointer grabs pause motion for precise dragging with explicit preview resume. No existing test assertion relaxed. [Observed failure and pending rerun](VALIDACAO.md#dev-2026-010). Modified tree, no new Git checkpoint asserted.


### DEV-2026-010 - final full persistent regression - 2026-12-10T16:27:01.103683-03:00

APROVADO - `.venv/Scripts/python.exe -m src.validate`: **108 passed, zero skipped/failures/errors, 441.98 s**. This full run verifies the preserved original region-editor tree and the same-screen artistic tabs, insertion pause for precise dragging/resizing, DACE/ADC, template persistence, authentication, original PDF/lightbox regressions and synthetic mobile/desktop cases. The earlier second modified run (106 passed / two failures, 587.74 s) remains historical evidence, not the final outcome. Separate directed V5.3 drag/resize run: one passed / 86.88 s. Existing 8789 and new 8793/8794 public routes and all 21 art routes verified HTTP 200; port 8787 did not respond, and no existing server was stopped. Canonical DACE/style code uses the existing `decorations.js`/`app.css` routes, avoiding new-route dependencies for running V5.2 instances. Subsequent actual-Studio hot-reload check exposed a retired artistic host keeping a ready flag: initialization now checks the live canvas and uses a new component bundle revision; final directed/actual-Studio checks pending. Base `44b7438534434dfedd9b86894dacaf287a4d4ed6`, modified tree. No commit or remote action asserted yet.


### DEV-2026-010 - final local verification before checkpoint - 2026-12-10T16:33:03.638199-03:00

APROVADO - final full persistent suite 108 passed / 441.98 s, followed by final directed `tests/test_v53.py`: **four passed / 61.04 s** after the artistic host initialization guard. Registration was then aligned with the original editor's module-level component pattern and a fresh actual synthetic Studio browser verified insertion, speed, version save and automatic restoration on **8798**. This later integration result is separate from the earlier full suite; no full rerun after module registration is claimed. The final Studio diagnostic supersedes the earlier ready-flag hypothesis: an already running instance retained an old Python builder that injected compatibility reexports as nested JavaScript. No existing operational server was interrupted. OS access denied the query needed to identify/restart the temporary 8797 listener, so a fresh final-source synthetic Studio was started on 8798 instead. This was an operating-system permission failure, not an automatic approval-review rejection. Earlier private helper failures remain preserved.

Implementation and validation are local. Existing 8789 and new 8793/8794/8796 deliver HTML; all 21 art routes return 200 on 8789/8793/8794. Port 8787 did not respond. The fictitious Experience is 8794; the actual final synthetic Studio is 8798. Only the seven generated raster subjects are new project art; no pupil photographs were generation inputs. Reports are exactly `V5_3_ARTISTIC_EXECUTION_REPORT.md` and `V5_3_ARTISTIC_VALIDATION.md` in ignored FEEDBACK_ATUAL, with prior feedback preserved outside that directory. The deterministic cycle finalizer checks coverage/preservation/privacy evidence and records fresh SHA-256 report manifests. No central finalizer executable was found in the inspected portable toolkit; the run-specific local finalizer is `outputs/finalize_v53.py`.

IMPLEMENTADO: partial for the full artistic ambition, yes for local DACE/ADC/IALE/celebration and 24 isolated DOB codes; TESTADO: yes as dated; VALIDADO MANUALMENTE: no human artistic/pedagogical acceptance; PENDENTE: human review of 26 portfolios, physical-device performance, independent source rigs, family-context/infrastructure decisions; BLOQUEADO: the two colliding DDMMAA-only child selections. School data, original templates/photos, original operational credentials and canonical PDFs remain preserved. Git base `44b7438534434dfedd9b86894dacaf287a4d4ed6`, modified tree with new public candidates. Audited checkpoint explicitly authorized by the V5.3 request; no push/deployment authorized or performed.

Public modified/new checkpoint inventory (includes preserved V5.2 dependencies; private helpers, reports, logs, databases and credentials remain ignored):

- `.gitignore`
- `README.md`
- `docs/ARCHITECTURE.md`
- `docs/ART_ASSET_REQUESTS.md`
- `docs/CLOUD_INFRASTRUCTURE_HANDOFF.md`
- `docs/HISTORICO_PROMPTS.md`
- `docs/SECURITY.md`
- `docs/TECHNICAL_MECHANISMS.md`
- `docs/TKCP_PLAYBOOK_PROPOSAL.md`
- `docs/V5_2_ENGINEERING.md`
- `docs/V5_3_ENGINEERING.md`
- `docs/VALIDACAO.md`
- `requirements.txt`
- `src/artistic_layer.py`
- `src/birthdate_codes.py`
- `src/experience_auth.py`
- `src/experience_server.py`
- `src/portfolio_cli.py`
- `src/portfolio_composition.py`
- `src/rendering/contrast.py`
- `src/rendering/pdf.py`
- `src/rendering/smart_layout.py`
- `src/rendering/typography.py`
- `src/template_editor/artistic.css`
- `src/template_editor/artistic.js`
- `src/template_editor/artistic.py`
- `src/template_editor/editor.js`
- `src/template_editor/model.py`
- `src/template_editor/ui.py`
- `tests/test_experience.py`
- `tests/test_v52.py`
- `tests/test_v53.py`
- `web/app.css`
- `web/app.js`
- `web/art/book.webp`
- `web/art/butterfly.webp`
- `web/art/environment/balloon.webp`
- `web/art/environment/bee.webp`
- `web/art/environment/cloud.webp`
- `web/art/environment/confetti.webp`
- `web/art/environment/crayon.webp`
- `web/art/environment/flower.webp`
- `web/art/environment/grass.webp`
- `web/art/environment/hummingbird.webp`
- `web/art/environment/ladybug.webp`
- `web/art/environment/leaf.webp`
- `web/art/environment/letters-numbers.webp`
- `web/art/environment/pencil.webp`
- `web/art/environment/plane.webp`
- `web/art/environment/rocket.webp`
- `web/art/environment/science-kit.webp`
- `web/art/environment/star.webp`
- `web/art/environment/sun.webp`
- `web/art/environment/watering-can.webp`
- `web/art/pinwheel.webp`
- `web/art/registry.json`
- `web/choreography.css`
- `web/choreography.js`
- `web/decorations.js`
- `web/fonts/breeserif-OFL.txt`
- `web/fonts/breeserif.ttf`
- `web/fonts/fredoka-OFL.txt`
- `web/fonts/fredoka.ttf`
- `web/fonts/nunito-OFL.txt`
- `web/fonts/nunito.ttf`
- `web/index.html`


### DEV-2026-010 - verified local implementation checkpoint - 2026-12-10T16:34:41.754665-03:00

APROVADO - local commit `1c039207defddcd09624a17f538705ec29e46da7`, committed `2026-12-10T16:34:04-03:00`, consolidates the 66 audited V5.2/V5.3 source/doc/art/font candidates on base `44b7438534434dfedd9b86894dacaf287a4d4ed6`. Working tree verified clean immediately afterward, with no non-ignored untracked files. No push, remote publication or real deployment. The final observed full suite is 108 passed / 441.98 s; later focused V5.3 four passed / 61.04 s and fresh actual Studio 8798 save/restore remain distinct observations. All prior failure/partial records are retained. Human artistic acceptance remains pending, as do two colliding DOB selections and documented infrastructure/rig/device work.

Static inspection detail: exact staged scope/content verification passed. `git diff --cached --check` reported four trailing-whitespace lines in the newly consolidated original upstream OFL license notices (`web/fonts/*-OFL.txt`); this whitespace check is REPROVADO, with notices preserved verbatim rather than rewriting license text. This is a known documentary formatting limitation, not an application test success or a functional regression. Sandbox read-only `.git` initially denied index.lock creation; the explicit V5.3 checkpoint authorization was then exercised through approved escalation, which succeeded. No automatic approval-review rejection occurred. This documentary adendum is committed separately so the implementation commit is not made self-referential. Final documentary checkpoint/tree status is recorded in private feedback after verification.


## DEV-2026-011

Registration: 2026-12-10T17:30:45.643021-03:00. Origin: current user-provided hotfix attachment (full available request below, sanitized). Student name and classified source path omitted explicitly. Objective: definitive evidence reconciliation, shared cover-name layout and integrity-verified regeneration of 26 private portfolios/PDFs, preserving legitimate later decisions, originals and credentials. Acceptance: corrected reported cover proven, all 26 compared to teacher classification, conflicts isolated, synthetic tests and actual operational checks, two sanitized feedback reports, safe local Git checkpoint. Publication preparation only; no public deployment. Base `5b83cd854af62317ec73b4b3149d91a60a22f218`, initial clean main tree. [Validation](VALIDACAO.md#dev-2026-011).

```text
# HOTFIX PRIORITÁRIO — RECONCILIAÇÃO DEFINITIVA E PREPARAÇÃO PARA PUBLICAÇÃO

## CONTEXTO

O proprietário confirmou acesso ao Portfolio Studio operacional na porta 8501. A porta 8798 corresponde ao ambiente sintético.

Foi identificado um problema crítico: fotografias experimentais utilizadas durante o desenvolvimento continuam associadas e aprovadas na base operacional, prevalecendo sobre fotografias corretamente classificadas pela professora através do Portfolio Photo Classifier.

Caso concreto confirmado visualmente:

- Aluna: [OMITTED: student full name].
- Evidência: CAPA_F01 / 00-1.
- Origem correta: [OMITTED: private classified source path].
- O portfólio atualmente apresenta uma fotografia experimental de um adulto.
- A professora classificou corretamente o retrato da criança no pendrive.

O horário atual exige máxima prioridade à entrega e publicação dos 26 portfólios.

## P0 — CORRIGIR A PRECEDÊNCIA DAS EVIDÊNCIAS

1. Auditar o banco operacional, associações, aprovações, caminhos físicos, hashes, arquivos otimizados, manifestos e eventuais caches.
2. Identificar a origem da fotografia experimental atualmente exibida.
3. Confirmar se a política de preservação das aprovações anteriores está impedindo a atualização correta.
4. Criar backup transacional antes de qualquer alteração.
5. Corrigir a associação CAPA_F01 da aluna mencionada, utilizando a fotografia corretamente classificada pela professora.
6. Validar visualmente e computacionalmente a substituição.
7. Preservar a fotografia anterior em histórico privado, mas impedir sua utilização na composição.

## P0 — AUDITORIA DOS 26 ALUNOS

Não restringir a correção ao caso identificado.

Examinar todas as associações dos 26 alunos e seus respectivos campos de evidência.

Comparar:

- Identidade do aluno.
- Código da evidência.
- Arquivo classificado pela professora.
- Arquivo atualmente associado.
- Hash da origem.
- Hash e proveniência da versão otimizada.
- Estado de aprovação.
- Arquivo efetivamente utilizado no portfólio.

Detectar divergências, fotografias experimentais, associações antigas e referências obsoletas.

A classificação inequívoca realizada pela professora deverá constituir a fonte primária das evidências, respeitando decisões pedagógicas explícitas posteriores.

Não substituir silenciosamente rejeições formais, correções manuais legítimas ou casos ambíguos.

Separar divergências inequívocas de conflitos que exigem decisão humana.

Não utilizar reconhecimento facial para determinar identidades.

Não excluir arquivos originais.

Não modificar o conteúdo do pendrive.

## P0 — SINCRONIZAÇÃO SIMPLIFICADA

Reutilizar o mecanismo de reconciliação existente.

O fluxo operacional principal deverá ser:

Selecionar pasta da turma → Examinar alterações → Validar associações → Sincronizar evidências → Atualizar portfólios.

Evitar duplicação desnecessária dos originais.

Manter cópias otimizadas locais, persistentes e independentes da conexão do pendrive.

A desconexão do pendrive não poderá apagar ou invalidar evidências existentes.

Preservar classificação e aprovação como estados distintos.

Não reclassificar manualmente fotografias já classificadas de forma inequívoca pela professora.

Manter ferramentas de revisão manual para exceções.

## P0 — CENTRALIZAÇÃO DA CAPA

Corrigir a matriz compartilhada de abertura.

- Centralizar o nome completo horizontalmente em relação à composição total.
- Aumentar seu destaque tipográfico.
- Permitir duas linhas centralizadas para nomes extensos.
- Aplicar ajuste automático de tamanho quando necessário.
- Preservar a estética infantil aprovada.
- Garantir consistência entre Studio, Experience e PDF.
- Validar os nomes dos 26 alunos.

## P0 — RECOMPOSIÇÃO E VALIDAÇÃO

Após corrigir as associações:

- Invalidar caches e manifestos obsoletos.
- Regenerar os portfólios afetados.
- Regenerar os PDFs correspondentes.
- Verificar todos os 26 portfólios.
- Confirmar que a fotografia experimental não aparece na capa corrigida.
- Confirmar que nenhuma fotografia experimental conhecida permanece nas composições finais.
- Verificar correspondência entre evidências aprovadas e arquivos efetivamente exibidos.
- Preservar as melhorias artísticas já implementadas.
- Preservar credenciais existentes.
- Verificar ausência de exposição pública indevida.

## P1 — PREPARAÇÃO PARA PUBLICAÇÃO

Preparar os artefatos necessários à infraestrutura Cloudflare.

Não realizar implantação pública antes da homologação da integridade das evidências e da autenticação.

Não bloquear a entrega com integração generativa, redesign completo do Studio ou funcionalidades secundárias.

Caso a V5.4 esteja em execução, preservar as melhorias concluídas e priorizar este hotfix.

## FEEDBACK OBRIGATÓRIO

Gerar em FEEDBACK_ATUAL:

- FINAL_RECONCILIATION_REPORT.md
- FINAL_DELIVERY_READINESS.md

Informar:

- Quantidade de alunos auditados.
- Quantidade de evidências comparadas.
- Divergências detectadas.
- Correções efetuadas.
- Conflitos ainda pendentes.
- Origem da fotografia experimental.
- Estado dos 26 portfólios e PDFs.
- Estado da preparação para publicação.
- Comandos e endereços operacionais verificados.

Não incluir fotografias, credenciais ou informações pessoais desnecessárias nos relatórios compartilháveis.

Executar os testes relevantes e checkpoint Git seguro conforme AIAD.

Abrir automaticamente a pasta FEEDBACK_ATUAL utilizando seu caminho absoluto verificado.

Disponibilizar o Portfolio Experience operacional atualizado para homologação.

Não declarar conclusão enquanto a correção da capa mencionada não estiver comprovada.
```

IMPLEMENTADO: no; TESTADO: baseline diagnostics pending; VALIDADO MANUALMENTE: no; PENDENTE: evidence audit, implementation, regeneration and checks.


### Progresso verificado para checkpoint de implementação — 2026-12-10T18:20:29.991858-03:00

Base `5b83cd854af62317ec73b4b3149d91a60a22f218`; árvore modificada em oito arquivos (sete rastreados e um novo teste). IMPLEMENTADO: sim; TESTADO: sim — diagnóstico inicial/final aprovado; suíte persistente 113 aprovados/759,02 s, anterior ao ajuste final de altura; 39 testes direcionados/83,64 s após esse ajuste. VALIDADO MANUALMENTE: parcial — inspeção visual do agente da capa corrigida no Studio, Experience e PDF e de amostras longas; não é aceite humano.

26 alunos/728 campos auditados; 647 arquivos externos, 492 classificados; 489 correspondências iniciais e três correções. As 492 associações finais conferem com a origem/derivado. 26 releases/PDFs ativos somente localmente, 338 páginas, nomes completos centralizados. Todos os arquivos exibidos foram comparados com banco/manifesto; 312 páginas intactas reaproveitadas. Originais locais (515 arquivos), 26 releases anteriores, textos, matrizes e credenciais preservados; backups transacionais e três revisões privadas; SQLite íntegro e auditoria entregue. Pacote Cloudflare preparado apenas localmente por allowlist, sem banco escolar/credenciais.

Navegador operacional ainda em andamento: 12/26 portfólios verificados por login HTTP, assets e PDF. Studio 8501 verificado em navegador; Experience 8793 serve releases novas. Autenticação HTTP local verificou ausência de sessão (401), recurso próprio (200), acesso cruzado (404) e logout (401). PENDENTE: terminar a revisão automatizada HTTP da turma, homologação humana, um campo de substituição sem origem classificada, 155 fotos não classificadas, dispositivos físicos e infraestrutura. BLOQUEADO: publicação pública até homologação/autorização específica. Checkpoint local autorizado ainda não criado neste registro; sem push/deploy. Falhas iniciais de montagem de testes e uma alternativa visual próxima do título foram corrigidas antes das aprovações acima; versões intermediárias inativas preservadas.

Escopo: `src/evidence_reconciliation.py`, `src/reconciliation_studio.py`, `src/rendering/preview.py`, `src/portfolio_composition.py`, `tests/test_final_reconciliation.py` (novo), `docs/EVIDENCE_RECONCILIATION.md`, `docs/HISTORICO_PROMPTS.md` e `docs/VALIDACAO.md`. Dados individualizados, backups, fotos, logs, PDFs e credenciais permanecem privados e fora do checkpoint.


### Resultado observado da intervenção DEV-2026-011

Registro de encerramento técnico local: 2026-12-10T18:26:05.128270-03:00; base `5b83cd854af62317ec73b4b3149d91a60a22f218`; implementação consolidada em oito arquivos no checkpoint anterior; esta etapa modifica somente os dois documentos de rastreabilidade. [Resultados e limites](VALIDACAO.md#dev-2026-011).

IMPLEMENTADO: sim — comparação conservadora, histórico transacional, sincronização explícita, capa compartilhada e proteção de hashes. TESTADO: sim — diagnóstico antes/depois; suíte persistente 113 aprovados/759,02 s antes do ajuste final de altura; 39 testes direcionados/83,64 s após esse ajuste. VALIDADO MANUALMENTE: parcial — inspeção visual do agente da capa, PDF e nomes longos; aceite humano não concedido. PENDENTE: homologação humana, um campo de substituição sem origem classificada, 155 fotos sem classificação e testes de infraestrutura/dispositivos. BLOQUEADO: publicação pública até homologação e autorização específica.

Auditoria: 26 alunos, 728 campos, 647 arquivos externos; 492 classificações reconhecidas, 489 correspondências iniciais, três correções confirmadas e 492 correspondências finais. Dois vínculos antigos divergentes foram substituídos; a capa removida anteriormente foi restaurada pela autorização explícita deste prompt. Aprovação das três novas evidências registrada separadamente da classificação. Fotografias anteriores, backups e identidades permanecem privados. Nenhuma imagem antiga identificada segue associada. Todos os 515 arquivos locais originais e 26 releases anteriores preservados; credenciais inalteradas. Banco íntegro e outbox entregue.

26 releases/PDFs atualizados e ativos somente localmente: 338 páginas, 492 fotos verificadas contra banco/manifesto/asset e servidas com hashes corretos em navegador automatizado. Capas com nome completo centralizado e ajuste de fonte; alternativa com proximidade do título rejeitada antes da ativação. Histórico, arte e regras pedagógicas preservados. Preparo Cloudflare local por allowlist, sem deploy, provisionamento, credenciais exportadas ou envio remoto. Checkpoint de implementação local verificado: `2556b64b36d7eca10456f3b083a094241214c412`; este registro documental é posterior e não contém hash autorreferente.

Arquivos criados/modificados:

- `src/evidence_reconciliation.py`
- `src/reconciliation_studio.py`
- `src/rendering/preview.py`
- `src/portfolio_composition.py`
- `tests/test_final_reconciliation.py`
- `docs/EVIDENCE_RECONCILIATION.md`
- `docs/HISTORICO_PROMPTS.md`
- `docs/VALIDACAO.md`


<a id="dev-2026-012"></a>

## DEV-2026-012 ? Synthetic Cloudflare homologation

Registration: 2026-12-10T22:06:25.006994-03:00; reception time not asserted. Origin: direct user message. Base `b6a6199b6f37345610ba3e49379027538c0105f5`; initially clean tree. Objective/acceptance: reuse existing Pages/Worker/D1/private R2 artifacts; safe local checkpoint, synthetic-only deployment, measured remote authentication/isolation/expiry/revocation/no-store tests and feedback. No real-data upload, resource deletion, paid service or Git push authorized. Omissions explicitly marked below remove personal paths/domain and account identifiers. [Validation](VALIDACAO.md#dev-2026-012).

### Full available prompt (sanitized)

```text
# DIPE 2026 ? CLOUD INFRASTRUCTURE DEPLOYMENT

Assuma a continuidade da implanta??o do projeto existente, aproveitando integralmente o c?digo, os artefatos e as valida??es j? realizados.

## 1. Infraestrutura provisionada e confirmada

- Diret?rio: [CAMINHO LOCAL SENS?VEL OMITIDO]
- Cloudflare: plano Free.
- Dom?nio: [DOM?NIO PESSOAL OMITIDO].
- Subdom?nio proposto: [SUBDOM?NIO PESSOAL OMITIDO].
- DNS Cloudflare: ativo.
- Universal SSL: ativo.
- Always Use HTTPS: ativado.
- TLS m?nimo: 1.2.
- Account ID: [IDENTIFICADOR DE CONTA OMITIDO]
- Zone ID: [IDENTIFICADOR DE ZONA OMITIDO]
- R2 bucket: portfolio-pedagogico-2026
- R2 Storage Class: Standard.
- R2: privado, sem dom?nio p?blico e sem URL r2.dev.
- D1 Database: portfolio-pedagogico-2026-db
- Database ID: [IDENTIFICADOR REMOTO OMITIDO]
- D1: vazio, sem tabelas.
- Regi?o R2 e D1: Eastern North America.
- Node.js: 26.15.0.
- npm: 11.21.3.
- Wrangler: 4.173.1.

## 2. Autentica??o

Wrangler j? autenticado via OAuth Device Authorization.
Comandos whoami, d1 info e r2 bucket list executados com sucesso.
Permiss?es concedidas:
- user:read
- offline_access
- account:read
- workers:write
- workers_routes:write
- workers_scripts:write
- workers_tail:read
- d1:write
- pages:write
- zone:read

Os avisos de escopos ausentes s?o intencionais, decorrentes do princ?pio de menor privil?gio.
N?o reautenticar desnecessariamente, n?o acessar diretamente o arquivo de credenciais e n?o expor tokens.
Utilizar a vers?o validada:
`npx wrangler@4.173.1`

## 3. Objetivo operacional

Inspecionar o estado atual do projeto e assumir a implanta??o automatizada da infraestrutura, evitando interven??es manuais desnecess?rias.
- Identificar os artefatos existentes de deployment.
- Conferir o relat?rio FINAL_DELIVERY_READINESS.md.
- Realizar checkpoint Git seguro, respeitando as altera??es locais existentes.
- Validar e configurar Wrangler.
- Utilizar os recursos R2 e D1 j? provisionados.
- Aproveitar o esquema SQL existente, sem reinventar a arquitetura.
- Configurar os bindings necess?rios.
- Preparar a implanta??o do frontend Pages e do Worker.
- Executar dry-run e valida??es locais.
- Implantar inicialmente uma vers?o de homologa??o com dados exclusivamente fict?cios.
- Testar a integra??o remota entre Worker, D1, R2 e frontend.
- Verificar a disponibilidade do subdom?nio pretendido e as permiss?es necess?rias para vincul?-lo.

## 4. Seguran?a obrigat?ria

- N?o tornar o bucket R2 p?blico.
- N?o habilitar r2.dev.
- N?o publicar dados pessoais no Pages, GitHub ou outros endpoints p?blicos.
- Validar autentica??o e autoriza??o individual no servidor.
- Testar isolamento entre dois portf?lios fict?cios.
- Testar tentativas de acesso direto a fotografias, HTMLs e PDFs sem autoriza??o.
- Testar expira??o e revoga??o de sess?es.
- Impedir cache p?blico de conte?dos privados.
- N?o registrar senhas, tokens ou dados pessoais em logs.
- N?o contratar servi?os pagos adicionais.
- N?o excluir recursos existentes.
- N?o realizar push ao GitHub sem autoriza??o.

N?o enviar dados reais dos alunos at? a aprova??o expressa da publica??o, valida??o externa da seguran?a e confirma??o institucional dos requisitos de tratamento e transfer?ncia internacional dos dados.

## 5. Protocolo de execu??o AIAD

Operar com autonomia dentro dos limites autorizados.
Priorizar simula??o, recupera??o segura, idempot?ncia, evid?ncias de execu??o e redu??o de interven??es humanas.
Se encontrar impedimento de permiss?o, indicar precisamente o escopo necess?rio, sem solicitar acesso irrestrito.
Utilizar o DIPE Mission Control e os protocolos existentes no projeto, distinguindo o progresso efetivamente validado das etapas apenas planejadas.

## 6. Entreg?veis

Produzir em FEEDBACK_ATUAL:
- CLOUD_DEPLOYMENT_REPORT.md
- CLOUD_DEPLOYMENT_VALIDATION.json
- SECURITY_TEST_REPORT.md

Incluir:
- Recursos utilizados.
- Configura??es efetivamente aplicadas.
- Comandos executados.
- URLs de homologa??o.
- Resultados dos testes.
- Consumo estimado das franquias gratuitas.
- Impedimentos encontrados.
- Evid?ncias de isolamento e autentica??o.
- Pend?ncias para publica??o definitiva.

Abrir a pasta FEEDBACK_ATUAL ao finalizar, seguindo o protocolo de feedback existente.
N?o considerar a implanta??o conclu?da apenas porque os comandos terminaram. Exigir evid?ncias de funcionamento remoto.
Inicie a execu??o imediatamente, avan?ando at? a homologa??o externa com dados fict?cios e interrompendo antes da publica??o dos dados reais.
```

IMPLEMENTADO: no; TESTADO: baseline read-only diagnostics APROVADO, runtime pending; VALIDADO MANUALMENTE: no; PENDENTE: configuration, synthetic remote tests and checkpoint; BLOQUEADO: not established.


### DEV-2026-012 ? verified synthetic runtime ? 2026-12-10T22:27:44.153746-03:00

Base `b6a6199b6f37345610ba3e49379027538c0105f5`; tree modified in this intervention only, with new deployment source, tests and documentation. Existing school data, private packages, real credentials and operational servers were not deployment inputs and were not replaced. [Validation](VALIDACAO.md#dev-2026-012); [mechanisms and commands](CLOUD_HOMOLOGATION.md).

- APROVADO ? read-only diagnostics before/after: operational database readable and zero pending audit export. Existing UI/launcher error history preserved; no unrelated UI correction asserted.
- APROVADO ? automated persistent `python -m src.validate`, native execution: 116 passed, zero failed/errors, one skipped, 392.17 s. Skip: launcher test port already occupied; existing process preserved. Three new directed tests separately passed in 2.55 s after helper refinements. Initial sandbox suite showed failures and was interrupted; it produced no complete approved result. Do not substitute historical test results for this observation.
- APROVADO ? `staging.py dry-run`: Worker compiled, 6.83 KiB raw / 2.50 KiB gzip. This standalone dry-run had no bindings; effective Pages bindings were subsequently downloaded and checked independently.
- APROVADO ? remote Pages advanced-mode deployment of the existing Worker, with existing ACCESS_DB / PRIVATE_PORTFOLIOS bindings. Provider calls the homologation project's `staging` branch its Production environment; no real release was published. Existing D1 additive schema applied: four application tables, only synthetic subjects and access verifiers plus operational hashed rate counters. R2 received eight newly generated synthetic objects, 42,214 bytes; completion markers last. No public R2 setting enabled; final read-only checks found r2.dev disabled and no public custom domain.
- APROVADO ? 79 remote HTTPS assertions: both subject identities, own-object SHA-256, cross-subject denial both ways, anonymous photo/manifest/PDF denial, direct HTML/PDF/source-path denial, missing Origin rejection, invalid/expired/revoked credentials, server-side session expiry, active-session invalidation after token revocation, logout, secure cookies, no-store and atomic rate limit. Expiry was forced for a just-created synthetic session through its verifier in D1; no claim of waiting one hour. Previously revoked synthetic verifiers remain revoked; a new second-subject credential was issued for continued homologation. Credentials absent from feedback and Git.
- APROVADO ? actual remote Chromium, 390/1366 px: two logins, decoded images, lightbox, downloaded PDF hashes, cross-subject 404 and logout; zero page errors. Four final login/identity/logout smoke checks across immutable and stable Pages URLs. Direct unsigned R2 photo/PDF/HTML requests returned 400 and no private content; this provider-level denial is distinguished from Worker 401/404 tests.
- APROVADO ? static checks: public package built from tracked web files only; source hashes match the deployed package. CSP retains no unsafe-eval and allows same-origin bundled fonts. Agent visually inspected the synthetic mobile screenshot; this is not human acceptance or physical-device validation.
- Earlier observed failures retained: Pages default creation delegated unsuccessfully, resolved by Pages-only creation mode; custom --config path rejected before upload, resolved by running in config directory; browser helper's hidden-text/eval waits corrected without relaxing CSP or identity checks; default Python HTTP agent denied at edge, resolved with browser-compatible agent; one CSP assertion used case-sensitive header lookup, corrected to HTTP case-insensitive semantics. First attempts are not counted as passes.
- N?O TESTADO ? independent external security review, institutional processing/international-transfer approval, real family traffic, human pedagogical acceptance and physical devices. BLOQUEADO ? real-data publication until explicit approval and these gates. Proposed personal-domain record returned NXDOMAIN; no domain association made. Automated DNS editing lacks Zone/DNS/Edit restricted to the intended zone; existing pages:write/zone:read retained. No broad reauthentication requested.

IMPLEMENTADO: sim for synthetic homologation; TESTADO: sim as above; VALIDADO MANUALMENTE: parcial (agent screenshot, no human acceptance); PENDENTE: domain association and independent/institutional/real-release gates; BLOQUEADO: real-data publication and automated DNS edit without scoped grant. Existing manual Mission Control consulted; human acceptance and real release not marked complete. Local checkpoint authorized and pending at this observation; no Git push, paid-service activation or resource deletion. New files: `cloudflare/pages-entry.js`, `cloudflare/pages.wrangler.toml.example`, `cloudflare/staging.py`, `tests/test_cloudflare_staging.py`, `docs/CLOUD_HOMOLOGATION.md`. Modified: `.gitignore`, `cloudflare/worker.js`, `web/app.js`, `web/_headers`, `docs/HISTORICO_PROMPTS.md`, `docs/VALIDACAO.md`. Private ignored run artifacts are not commit candidates.


### DEV-2026-012 ? local checkpoint and feedback verified ? 2026-12-10T22:32:33.693448-03:00

APROVADO ? implementation checkpoint `10b4737e13870ee02b82fd715350be0f47909fbc`, committed `2026-12-10T22:29:18-03:00`, contains exactly the 11 audited deployment/source/test/documentation files. Immediately afterward the tree was clean with no non-ignored untracked files. No push was performed. Staged whitespace check passed; 94 tracked/candidate text files had zero complete school-name matches and zero synthetic credential values. Both traceability documents have one formal DEV-2026-012 entry and reciprocal relative links. Existing historical entries were not rewritten.

The three requested private artifacts were generated and checked: `CLOUD_DEPLOYMENT_REPORT.md`, `CLOUD_DEPLOYMENT_VALIDATION.json`, `SECURITY_TEST_REPORT.md`. Prior feedback (two files) was archived with verified SHA-256 before replacement; current reports and their manifest contain no credential values or personal local paths. Detailed evidence is ignored and remains outside this commit. Final report HEAD will be refreshed after this documentary addendum is committed, avoiding a self-referential hash. Current changes at this observation are only these two documentation appends; no new application tests are claimed for this documentation-only step.

IMPLEMENTADO: sim, synthetic cloud homologation; TESTADO: sim, 116 passed/one occupied-port skip, three directed tests, 79 remote HTTPS assertions, two actual Chromium flows and four final two-origin smoke checks. VALIDADO MANUALMENTE: parcial by agent on synthetic mobile screenshot; no human acceptance. PENDENTE: definitive domain, independent security validation, institutional processing/transfer approval and human real-portfolio/device acceptance. BLOQUEADO: real-data publication; automated DNS edit without restricted Zone/DNS/Edit grant. All existing real data/credentials and resources remain private; no paid service, resource deletion, Git push or real-data upload.

[Validation](VALIDACAO.md#dev-2026-012)


<a id="dev-2026-013"></a>

## DEV-2026-013 - Paired access and final production preparation

Registration: 2026-12-10T23:02:15.738928-03:00; no reception timestamp asserted. Origin: user-provided attachment, read in full. Base `40af2d29aa14faf81ce65845649cbf19634c2373`; initially clean tree. Objective: preserve complete existing product, implement secret individual link plus exactly four-character code, representative synthetic homologation, resumable gated real publication and private 26-family delivery preparation. No real upload until express/institutional approvals and independent review; no message sending or Git push. Domain and remote resource identifier omissions marked. [Validation](VALIDACAO.md#dev-2026-013).

### Full available prompt (sanitized)

```text
# DIPE 2026 — FINAL PRODUCTION DELIVERY | RUMO A 100%

## 1. MISSÃO PRINCIPAL

Assuma integralmente a continuidade do projeto DIPE 2026, avançando da homologação técnica da infraestrutura Cloudflare para a preparação e entrega definitiva dos 26 portfólios pedagógicos reais.

O objetivo não é produzir outro protótipo simplificado, mas disponibilizar o produto completo, visualmente encantador, funcional, animado, responsivo, acessível e fiel à versão desenvolvida localmente.

O produto deverá proporcionar aos pais e responsáveis uma experiência emocionalmente marcante, valorizando a trajetória pedagógica das crianças ao longo de 2026.

Priorize a conclusão efetiva do produto, evitando retrabalho, provisionamentos redundantes e ciclos de testes desnecessariamente repetitivos.

## 2. ESTADO ATUAL CONFIRMADO

A infraestrutura Cloudflare foi provisionada e homologada no ciclo DEV-2026-012.

Recursos disponíveis:

- Domínio: [PERSONAL DOMAIN OMITTED].
- Subdomínio pretendido: [PERSONAL DOMAIN OMITTED].
- Cloudflare Free.
- Universal SSL ativo.
- Always Use HTTPS ativo.
- TLS mínimo 1.2.
- Pages: dipe-2026-homolog.
- Worker integrado ao Pages em Advanced Mode.
- R2 privado: portfolio-pedagogico-2026.
- D1: portfolio-pedagogico-2026-db.
- Binding D1: ACCESS_DB.
- Binding R2: PRIVATE_PORTFOLIOS.
- Database ID: [REMOTE DATABASE ID OMITTED].
- Wrangler 4.173.1 autenticado e operacional.
- Node.js e npm instalados.

Resultados anteriores:

- 116 testes locais aprovados.
- 79 verificações HTTPS aprovadas.
- Dois fluxos completos de navegador aprovados.
- Isolamento entre portfólios fictícios validado.
- R2 privado validado.
- Integração D1, R2, Pages e Worker validada.

Consultar os relatórios anteriores e preservar suas evidências.

Não repetir a construção da infraestrutura.

## 3. PRESERVAÇÃO INTEGRAL DO PRODUTO REAL

Utilizar como referência visual e funcional obrigatória a aplicação existente em:

`http://127.0.0.1:8793`

A versão hospedada deverá preservar integralmente:

- Os 26 portfólios pedagógicos reais.
- A identidade visual desenvolvida.
- A arquitetura Long Scroll Storytelling.
- As capas personalizadas.
- Todos os capítulos pedagógicos.
- Fotografias e registros individuais.
- Textos e narrativas.
- Ilustrações e elementos tridimensionais.
- Fundos personalizados.
- Elementos decorativos.
- Animações e transições.
- Efeitos de rolagem.
- Lightbox das fotografias.
- Navegação entre capítulos.
- Modo leitura.
- Opção de redução de movimento.
- Download do PDF individual.
- Encerramento e celebração.
- Responsividade para celulares e computadores.

É expressamente proibido substituir o produto real por versões geométricas, simplificadas ou meramente demonstrativas na entrega definitiva.

Reutilizar todos os artefatos já processados.

## 4. AUTENTICAÇÃO — QUATRO CARACTERES OBRIGATÓRIOS

### 4.1. Perfil do público-alvo

O produto será utilizado por pais e responsáveis com diferentes níveis de alfabetização, incluindo pessoas com alfabetização funcional limitada e pouca familiaridade tecnológica.

A facilidade de acesso é um requisito obrigatório de projeto.

O usuário rejeitou expressamente códigos de 43 caracteres e de 10 caracteres.

### 4.2. Formato definitivo

Cada responsável deverá digitar exclusivamente um código de quatro caracteres alfanuméricos.

Exemplos ilustrativos:

- K7M4
- B3T8
- F9R2
- H5C7

Requisitos:

- Exatamente quatro caracteres.
- Letras e números.
- Sem símbolos.
- Sem hífens.
- Sem espaços obrigatórios.
- Sem distinção entre maiúsculas e minúsculas.
- Excluir caracteres visualmente ambíguos, como O, 0, I, L e 1.
- Gerar códigos aleatoriamente por mecanismo criptograficamente seguro.
- Garantir unicidade entre os 26 códigos ativos.
- Não derivar códigos de matrícula, nascimento ou nome.

Não aumentar o comprimento do código digitável.

### 4.3. Segurança transparente ao usuário

Como quatro caracteres possuem baixa entropia para autenticação isolada, implementar obrigatoriamente uma arquitetura combinada:

1. Link individualizado contendo um identificador secreto criptograficamente forte, com pelo menos 128 bits de entropia.
2. Código digitável de quatro caracteres.
3. Validação conjunta dos dois elementos pelo servidor.
4. Sessão autenticada individual.

O identificador forte estará incorporado ao link entregue ao responsável. Ele não precisará conhecê-lo, copiá-lo ou digitá-lo manualmente.

A página genérica do portal não deverá permitir localizar ou acessar qualquer criança utilizando apenas os quatro caracteres.

Proteger o segredo do link contra vazamento em logs, analytics, cabeçalhos Referer, recursos externos e mecanismos de compartilhamento. Avaliar o uso de fragmento de URL com troca segura por contexto temporário de autenticação.

Não utilizar nomes, matrículas ou informações escolares nas URLs.

Implementar:

- Verificadores protegidos criptograficamente no D1.
- Comparação segura dos verificadores.
- Limitação de tentativas por link, cliente e orçamento global.
- Proteção contra força bruta distribuída.
- Bloqueio temporário e progressivo.
- Mecanismo seguro de recuperação e reemissão.
- Expiração e revogação das credenciais.
- Sessões individuais.
- Cookies Secure, HttpOnly e SameSite.
- Respostas privadas com Cache-Control: no-store.
- Mensagens de erro genéricas e facilmente compreensíveis.

Evitar bloqueios permanentes provocados por terceiros.

Revogar as chaves fictícias anteriormente compartilhadas.

Caso a autenticação de quatro caracteres não possa ser protegida adequadamente, preservar o requisito de usabilidade e interromper a publicação real até resolver a segurança arquitetural.

Não liberar autenticação baseada exclusivamente nos quatro caracteres.

## 5. UX/UI — ACESSIBILIDADE E ENCANTAMENTO

A interface de autenticação deverá ser extremamente simples.

Implementar:

- Quatro posições visuais grandes para digitação, preferencialmente utilizando um único campo de entrada acessível.
- Conversão automática para maiúsculas.
- Suporte a colar o código completo.
- Correção simples de caracteres.
- Botão grande de acesso.
- Textos curtos e linguagem simples.
- Feedback visual imediato.
- Indicador de carregamento.
- Contraste adequado.
- Áreas de toque confortáveis.
- Compatibilidade com leitores de tela.
- Navegação por teclado.
- Compatibilidade com smartphones de baixo desempenho.

Não exigir:

- Cadastro de usuário.
- E-mail.
- Matrícula.
- Data de nascimento.
- Senhas extensas.
- Instalação de aplicativos.
- Conhecimentos técnicos.

A identidade visual da tela de autenticação deverá harmonizar com o produto Memórias que florescem.

O acesso deve ser fácil, intuitivo e emocionalmente acolhedor.

## 6. DESEMPENHO E EXPERIÊNCIA MOBILE

Priorizar a utilização em smartphones e conexões móveis.

Implementar ou preservar:

- Lazy loading das fotografias.
- Carregamento prioritário da capa.
- Imagens WebP otimizadas.
- Carregamento progressivo dos capítulos.
- Prevenção de deslocamentos inesperados de layout.
- Animações fluidas.
- Respeito à preferência prefers-reduced-motion.
- Tratamento de conexões lentas.
- Recuperação de falhas de carregamento.
- Downloads confiáveis dos PDFs.
- Feedback visual para operações demoradas.

Não degradar a qualidade visual desnecessariamente.

Equilibrar qualidade gráfica, consumo de dados, desempenho e estabilidade.

## 7. IMPLANTAÇÃO DEFINITIVA

Reutilizar a infraestrutura existente.

Preparar:

- Isolamento entre produção e homologação.
- Bindings corretos.
- Esquema SQL e migrações necessárias.
- Inventário dos 26 portfólios.
- Manifestos individuais.
- Fotografias e PDFs.
- Credenciais individualizadas.
- Upload retomável.
- Upload idempotente.
- Verificação de integridade por SHA-256.
- Controle de completude.
- Rollback seguro.
- Recuperação operacional.

O domínio definitivo pretendido será:

`https://[PERSONAL DOMAIN OMITTED]`

Caso a associação do domínio exija intervenção manual, fornecer o procedimento exato no painel Cloudflare, evitando ampliar desnecessariamente as permissões OAuth.

Não tornar o R2 público.

Não habilitar r2.dev.

Não contratar planos pagos adicionais.

Manter o consumo dentro das franquias gratuitas sempre que possível, sem afirmar garantia absoluta de custo zero.

## 8. OTIMIZAÇÃO DO PROCESSO DE UPLOAD

O pacote real anteriormente preparado possui aproximadamente 466,47 MB.

Não executar uma nova inicialização completa do Wrangler para cada arquivo, caso exista alternativa segura mais eficiente.

Avaliar:

- Upload em lote.
- API S3 compatível com R2.
- Reutilização de conexões.
- Concorrência controlada.
- Controle de falhas individuais.
- Retomada após interrupção.
- Manifesto de arquivos enviados.
- Validação de hashes.
- Indicador de progresso.
- Estimativa de tempo restante baseada em medições reais.

Não solicitar nem expor credenciais administrativas irrestritas.

Se forem necessárias novas credenciais, solicitar exclusivamente a permissão mínima aplicável ao bucket.

## 9. ENTREGA AOS RESPONSÁVEIS

Preparar um mecanismo de distribuição individual.

Para cada um dos 26 portfólios, gerar localmente:

- Link individual de acesso.
- Código alfanumérico de quatro caracteres.
- Mensagem personalizada de entrega via WhatsApp.
- Identificação interna do aluno.
- Controle de entrega.
- Controle de reemissão e revogação.

Exemplo de mensagem:

Olá, família!

Preparamos com muito carinho um portfólio especial com as memórias, descobertas e conquistas de 2026.

Abra o link que enviamos e digite seu código de quatro caracteres para acessar.

Esperamos que gostem de reviver esses momentos tão especiais!

Priorizar a entrega do link e do código por meios privados e, quando viável, separados.

Não publicar a relação de credenciais em repositórios, relatórios públicos ou páginas da aplicação.

Não disparar mensagens automaticamente sem autorização.

## 10. HOMOLOGAÇÃO E CRITÉRIOS DE ACEITAÇÃO

Validar:

- Fidelidade visual à aplicação local.
- Completude dos 26 portfólios.
- Correspondência correta entre criança, fotografias, textos e PDF.
- Autenticação com quatro caracteres.
- Negação de acesso utilizando somente o código.
- Negação de acesso com link e código incompatíveis.
- Isolamento individual.
- Proteção contra força bruta.
- Acesso direto não autorizado aos arquivos.
- Expiração e revogação.
- Carregamento mobile.
- Animações e transições.
- Lightbox.
- Navegação.
- Modo leitura.
- Download de PDF.
- Logout.
- Recuperação de falhas.

Utilizar prioritariamente testes direcionados às alterações deste ciclo, preservando as evidências válidas anteriores.

Antes da publicação real, utilizar um portfólio sintético representativo de toda a estrutura visual do produto, sem fotografias ou informações pessoais reais.

A aprovação técnica automatizada não substitui a revisão independente de segurança, o aceite humano e a autorização institucional.

Não enviar dados reais de crianças antes da aprovação expressa da publicação e da confirmação dos requisitos institucionais, de privacidade e de transferência internacional de dados.

Deixar todo o procedimento de publicação preparado, preferencialmente mediante uma única operação autorizada, retomável e auditável.

## 11. DIPE MISSION CONTROL

Atualizar os registros técnicos de progresso sem simular conclusões inexistentes.

Distinguir:

- Implementado.
- Testado.
- Homologado tecnicamente.
- Validado manualmente.
- Pendente.
- Bloqueado.
- Publicado.

A meta de 100% somente será atingida quando:

- Os 26 portfólios estiverem disponíveis no ambiente definitivo.
- A autenticação simplificada estiver funcional.
- O isolamento individual estiver comprovado.
- O domínio definitivo estiver operacional.
- Os PDFs estiverem disponíveis.
- As validações independentes estiverem concluídas.
- A publicação tiver sido devidamente autorizada.
- As instruções de acesso estiverem prontas para entrega.

## 12. PROTOCOLO AIAD

Seguir integralmente os protocolos existentes de desenvolvimento.

- Autonomia operacional.
- Simulação-first.
- Validação proporcional.
- Checkpoint Git seguro.
- Preservação dos artefatos existentes.
- Recuperação após falhas.
- Evidências objetivas.
- Feedback estruturado.
- Não realizar push sem autorização.
- Não expor segredos.
- Não excluir recursos existentes desnecessariamente.

Não interromper a execução para decisões triviais que possam ser resolvidas autonomamente dentro dos limites autorizados.

## 13. ENTREGÁVEIS

Gerar em FEEDBACK_ATUAL:

- FINAL_PRODUCTION_READINESS.md
- FINAL_PRODUCTION_VALIDATION.json
- PUBLICATION_RUNBOOK.md

Preparar separadamente, em diretório privado e ignorado pelo Git:

- Relação individualizada dos 26 links e códigos.
- Mensagens de entrega.
- Inventário dos objetos de produção.
- Manifesto de integridade.
- Controle de publicação e recuperação.

Nos relatórios de feedback, informar:

- Quantidade de portfólios preparados.
- Quantidade efetivamente publicada.
- Fidelidade visual.
- Resultado da autenticação simplificada.
- Testes executados.
- Situação do domínio.
- Estimativa fundamentada do upload.
- Consumo projetado.
- Impedimentos.
- Próxima ação humana indispensável.

Não incluir credenciais nos relatórios enviados ao ChatGPT.

Abrir FEEDBACK_ATUAL ao finalizar.

## 14. ORDEM FINAL DE EXECUÇÃO

Avance imediatamente rumo à conclusão definitiva.

Não reconstrua a infraestrutura.

Não reinvente o produto.

Não simplifique a experiência visual.

Não aumente o código digitável além dos quatro caracteres.

Automatize tudo o que puder ser automatizado com segurança.

Deixe o produto no último ponto operacional anterior à publicação autorizada dos dados reais, com todos os mecanismos preparados para a liberação definitiva.

Nossa missão é entregar uma experiência tecnológica invisível em sua complexidade, extremamente simples em sua utilização e extraordinária em seu impacto emocional sobre as famílias.
```

IMPLEMENTADO: no; TESTADO: baseline read-only diagnostics APROVADO; VALIDADO MANUALMENTE: no; PENDENTE: implementation and directed validation; BLOQUEADO: real-data publication pending required approvals.


### DEV-2026-013 - observed final preparation and synthetic acceptance - 2026-12-10T23:57:48.461522-03:00

Base `40af2d29aa14faf81ce65845649cbf19634c2373`; working tree modified with deployment/authentication/frontend/test/documentation changes; no real upload or Git push. [Mechanisms and limitations](PAIRED_PRODUCTION_ACCESS.md).

- APROVADO - read-only diagnostics and recent sanitized app/error/audit tails; existing historical UI/launcher errors preserved. Reference Experience 8793 returns HTTP 200; no existing operational process interrupted.
- APROVADO - private real preparation: 26 identities, 26 full PDF cover names, 338 pages and 492 photographic evidence hashes matched approved school records; 1,584 allowlisted objects/466,467,239 bytes with SHA-256 verified. Existing real releases, credentials, matrices, source photos and school database were not replaced. Twenty-six unique CSPRNG four-character letter/digit codes and 256-bit fragment links generated locally only; separate private delivery messages/status, no messages sent.
- APROVADO - persistent regression `python -m src.validate`: 118 passed, zero failures/errors, one occupied-port launcher skip, 359.54 s. This run predates final local controller recovery/safety refinements and code-field presentation. Later final directed `tests/test_paired_access.py tests/test_cloudflare_staging.py`: seven passed/4.83 s. No second full-suite run claimed. Actual Worker/transactional SQLite harness separately records 36 assertions, including different-client shared budgets, global budget, temporary recovery, realm separation and one-use race.
- APROVADO - 513 HTTPS assertions on the complete synthetic adapter: link/code binding, code-alone denial, 138 object hash checks plus cache/status assertions, cross-subject denial, invalid/expired/revoked credentials, server-side context/session expiry, logout, cookie flags, native D1 concurrent consumption, bounded backoff and fixture-seeded link-budget saturation. Remote saturation did not weaken policy. This is not an independent distributed penetration test.
- APROVADO - final full-product synthetic revision: same 13-module template/rendering/frontend pipeline with fictitious narratives and illustrated photographs. Original cover's embedded teacher label removed only in its synthetic derivative. Name semantic origin restored so centering/typography follow the actual local rule; earlier synthetic revision and visual evidence retained. Two allowed-overlap notices inherited from synthetic project-4 geometry remain disclosed for human review.
- APROVADO - final job uploaded 140 objects/25833806 bytes in 83.92 s using two reused TLS connections, native R2 checksum validation, HEAD integrity and markers last; activated only afterward. The first complete synthetic upload measured 25,824,344 bytes/85.36 s, supporting a 26-55 minute real-upload planning range plus verification, not a guarantee. The same automatic post-publication verifier checked both final synthetic identities, all objects, no-store, isolation and logout.
- APROVADO - final Chromium 390/1366 px: both 13-chapter views/layers decoded, four-character input normalization/paste, identity, lightbox and next in a two-photo chapter, reading, reduced motion, index, animations/celebration, actual 13-page PDF download/hash, isolation and logout; mobile failed-image retry and session reload recovery. No secret observed in request URL/Referer/storage; zero external hosts and zero page errors. Agent visually inspected final empty code field and centered synthetic cover. Not human pedagogical or physical-device/screen-reader acceptance.
- APROVADO - existing D1/R2 reused with additive paired schema and isolated realms, peppers, host cookies and R2 prefixes; separate empty production Pages portal prepared. R2 dev URL remains disabled and no public domain is attached. Production has no real rows and no upload job configured. Prior fictitious credentials revoked, including old immutable legacy deployment. Gated real publication with false approval flags stops before remote operations; production registry still 26 prepared/not sent and zero real uploads.
- Observed helper failures retained/corrected: only five projects had saved templates, so reused the established 13-project selector; network-idle wait timed out, replaced with DOM/image criteria; synthetic cover's single-photo next button correctly disabled and navigation tested on two-photo chapter; transient Windows evidence replacement failure gained bounded atomic retry with fault injection; one new test block was initially misplaced and corrected before final seven passes. An initial synthetic-browser timeout exposed a fictitious fragment in diagnostic text: log redacted and that invite revoked/reissued; final wrappers suppress secret-bearing exception messages. No real link was exposed.
- BLOQUEADO - real upload/publication until express authorization bound to plan, independent security review, institutional processing/international-transfer confirmation and human acceptance. Proposed canonical domain returns NXDOMAIN; no DNS/association change. Exact manual Pages/CNAME procedure prepared without requesting broader OAuth. N?O TESTADO - real upload/rollback, independent review, physical devices and actual assistive-technology sessions.

IMPLEMENTADO: sim for paired access, complete synthetic homologation, private 26-family preparation and gated/resumable controller. TESTADO: sim within the above evidence. HOMOLOGADO TECNICAMENTE: synthetic only. VALIDADO MANUALMENTE: partial by agent, not human acceptance. PENDENTE: canonical domain and independent/institutional/human approvals. BLOQUEADO: real publication. PUBLICADO: two synthetic portfolios and an empty production frontend; zero real portfolios. Mission Control technical state recorded privately; manual human checkboxes untouched and 100% not claimed.

New files: `cloudflare/paired-schema.sql`, `cloudflare/paired-worker.js`, `cloudflare/upload-worker.js`, `cloudflare/production.py`, `web/access.js`, `tests/paired_access_harness.mjs`, `tests/test_paired_access.py`, `docs/PAIRED_PRODUCTION_ACCESS.md`. Modified: `.gitignore`, `README.md`, `cloudflare/pages-entry.js`, `cloudflare/staging.py`, `cloudflare/worker.js`, `web/app.js`, `web/app.css`, `tests/test_cloudflare_staging.py`, `docs/SECURITY.md`, `docs/HISTORICO_PROMPTS.md`, `docs/VALIDACAO.md`. All credential registries, secrets, school artifacts, logs, feedback and runtime configurations remain ignored. Local checkpoint authorized, pending at this observation. No paid plan, resource deletion or external message sending.

[Validation](VALIDACAO.md#dev-2026-013)


### DEV-2026-013 - final guard refinement - 2026-12-11T00:04:04.924573-03:00

The final paired context exchange now clears any previous subject session when a new valid individual link is opened, avoiding stale identity on shared devices. Final transactional Worker harness: 38 assertions passed; final directed set: seven passed in 2.50 s. The late image recovery change retries all failed background/content layers together. These refinements are subsequent to the full-suite snapshot and are verified separately; no new full-suite run asserted. Both empty-production and homologation deployments use this final source. The 513 earlier HTTPS protocol assertions remain preserved as their own dated observation, not silently re-dated.

Canonical production remains empty; real approval template remains false and is bound to the refreshed public-inventory/plan hash. No real credential distribution or upload. One-time initial production controller and future updates/rollback limitations remain documented. The current request was registered on December 10; later test/commit dates may be December 11 in America/Sao_Paulo and must not be confused with reception time.


### DEV-2026-013 - final remote guard checks - 2026-12-11T00:05:48.817682-03:00

APROVADO - the last deployed revision completed both full Chromium flows again, now explicitly aborting both first-scene layers, recovering them together, and exchanging a different link while authenticated to verify the previous subject session becomes unauthorized. All 13 chapters and original features still pass; no secret URL/Referer/storage leaks, no external hosts/page errors. Eighteen SHA-256 comparisons match the six shared visual modules in local 8793 and both remote portals. A direct remote D1 read confirms zero production subjects. The current synthetic upload job is activated/closed; the production uploader has no job binding. Seven final directed tests/2.50 s and 38 transactional assertions are distinct from the earlier 118-pass full-suite snapshot and the 513-assertion protocol run. Real approvals, publication and message delivery remain zero/pending.


### DEV-2026-013 - verified local implementation checkpoint - 2026-12-11T00:08:58.057121-03:00

APROVADO - local implementation commit `da40889dfca13a119d4995cb2e0d0d374fc35587`, committed `2026-12-11T00:07:17-03:00`, contains exactly 19 audited source/test/documentation files. Tree was clean afterward, with no non-ignored untracked files. No Git push. Staged whitespace check passed; static privacy audit checked 102 text files with zero complete school names or prepared strong credential secrets. Formal ID uniqueness, reciprocal references and relevant relative links verified. The last CLI boundary also suppresses unexpected exception messages; its real-publication attempt with false approval flags again stopped before any remote operation.

Three current-cycle private feedback artifacts generated and SHA-256 checked: `FINAL_PRODUCTION_READINESS.md`, `FINAL_PRODUCTION_VALIDATION.json`, `PUBLICATION_RUNBOOK.md`. Prior feedback (three reports) archived with matching hashes; revisions retained. Production has 26 prepared private delivery records, zero messages sent and zero real uploads/remote production subjects. Final synthetic browser acceptance includes both failed image layers and changing links invalidating the previous session. Human/institutional/independent approvals and canonical domain remain pending; no 100% claim. The report HEAD is refreshed after this documentary adendum rather than placing a self-referential hash in it.

This adendum changes only the two traceability documents. IMPLEMENTADO: sim for authorized preparation; TESTADO: sim as separately dated; HOMOLOGADO TECNICAMENTE: synthetic only; VALIDADO MANUALMENTE: partial by agent, no human acceptance; PENDENTE: manual domain and external/institutional/human review; BLOQUEADO: real publication; PUBLICADO: empty public production portal and two synthetic profiles, zero real profiles. No new test run is claimed for this documentation-only change.

[Validation](VALIDACAO.md#dev-2026-013)


<a id="dev-2026-014"></a>

## DEV-2026-014 — Kit privado de entrega controlada

Data de registro: 2026-12-11T02:47:34-03:00; horário de recebimento não inferido. Origem: solicitação explícita na conversa. Base Git `b80ef1de8b11ea4cefdf4a71697f3e32c936df85`; árvore inicialmente limpa. Sanitização: domínio identificável omitido; nenhum nome, código ou link secreto copiado.

Prompt completo disponível, sanitizado:

# DIPE 2026 — KIT DE ENTREGA CONTROLADA À PROFESSORA

O domínio [domínio canônico omitido] foi associado manualmente ao projeto Pages de produção e já responde pelo navegador. O painel Cloudflare ainda apresenta status Verifying.

Utilizar as 26 credenciais reais previamente preparadas no ciclo DEV-2026-013, disponíveis em:
`private_output/production-DEV-2026-013/access-private.json`

Não regenerar nem alterar os códigos existentes.

Produzir um kit privado de distribuição contendo:

1. CONTROLE_ENTREGA_PROFESSORA.pdf
- Formato A4 vertical.
- Identidade visual do projeto Memórias que florescem.
- Design limpo, econômico e adequado à impressão.
- Relação dos 26 alunos em ordem alfabética.
- Numeração sequencial.
- Nome completo.
- Código individual de quatro caracteres, em destaque.
- Campo para marcar a entrega.
- Campo para registrar a data de entrega.
- Identificação da turma e da professora.
- Indicação de documento confidencial.

2. LINKS_INDIVIDUAIS.xlsx
- Nome completo do aluno.
- Link individual clicável.
- Status de entrega.
- Data de entrega.
- Observações.
Não incluir os códigos nessa segunda relação.

3. MENSAGENS_WHATSAPP.xlsx
Preparar mensagens individuais, acolhedoras, extremamente simples e adequadas a responsáveis com baixa familiaridade tecnológica.
Separar a mensagem contendo o link da mensagem contendo o código de acesso.
Validar a correspondência entre os 26 alunos, seus links, códigos e portfólios.
Salvar tudo em um diretório privado, ignorado pelo Git, denominado KIT_ENTREGA_PROFESSORA.
Abrir automaticamente essa pasta no Explorador de Arquivos.
Não expor credenciais no terminal, nos relatórios de feedback ou no GitHub.
Não enviar mensagens automaticamente.
Identificar os documentos como preparados para entrega, mas ainda não liberados enquanto a publicação real e as aprovações necessárias estiverem pendentes.
Não repetir suítes completas de testes nem reconstruir a infraestrutura. Validar somente os artefatos produzidos nesta intervenção.
Seguir os protocolos AIAD existentes.

Objetivo e aceitação: exatamente três documentos privados para 26 registros, correspondência verificada, credenciais preservadas, arquivos ignorados, sem envio/publicação. Infraestrutura e suítes completas fora do escopo.

[Validação](VALIDACAO.md#dev-2026-014)


### DEV-2026-014 — Entrega local e evidências observadas — 2026-12-11T02:50:04-03:00

IMPLEMENTADO: sim; três documentos privados em `KIT_ENTREGA_PROFESSORA`, PDF A4 vertical de uma página e duas planilhas de 26 registros. TESTADO: sim; APROVADO na releitura independente do PDF e das planilhas, ordem alfabética, 26 nomes/códigos, links clicáveis exatos, mensagens separadas, campos de data vazios, status não liberado e ausência de células de código na relação de links. APROVADO: correspondência dos 26 registros com cadastro/mapa/sujeito/versão ativa local/manifesto e hash; credencial original byte a byte preservada. APROVADO: três arquivos ignorados pelo Git e hashes dos artefatos reconferidos. Nenhum dado pessoal ou segredo foi incluído no feedback.

VALIDADO MANUALMENTE: parcial; revisão visual pelo agente do mesmo layout com dados fictícios substitutos. NÃO TESTADO: revisão manual do Excel e aceite humano dos documentos. Diagnóstico `python -m src.diagnostics`: APROVADO, banco somente de leitura acessível, 26 alunos; testes históricos do diagnóstico não representam nova execução. Não executadas suítes completas nem testes remotos, conforme escopo. Logs recentes consultados; erros históricos ConnectionAbortedError/RuntimeError não foram reproduzidos nem alterados fora deste escopo.

Explorador: pasta solicitada confirmada aberta; seleção/primeiro plano não confirmados. Primeira automação de janela teve UnauthorizedAccessException no isolamento; repetição elevada autorizada confirmou a pasta. Feedback anterior preservado com hashes em evidência privada antes de atualizar a vista corrente. Feedback atual: dois relatórios sanitizados de kit; Mission Control técnico atualizado em evidência privada, sem modificar aprovações humanas.

PENDENTE: publicação real e aprovações expressa, institucional e de segurança externa. BLOQUEADO: liberação da entrega até cumprimento dessas condições; todos os documentos estão preparados, ainda não liberados. PUBLICADO: nenhum dado nesta intervenção; mensagens enviadas: zero. Domínio associado/respondendo e painel Verifying são informações do operador, não uma nova verificação do agente.

Base/HEAD `b80ef1de8b11ea4cefdf4a71697f3e32c936df85`. Entrega local sem commit ou push autorizado nesta solicitação. Arquivos rastreados modificados: somente `docs/HISTORICO_PROMPTS.md` e `docs/VALIDACAO.md`; árvore modificada. Nenhum arquivo não ignorado adicional esperado. Artefatos, geradores e evidências permanecem privados/ignorados. Comandos e hashes detalhados apenas no feedback sanitizado. Estrutura pedagógica, originais e infraestrutura preservados.


<a id="dev-2026-015"></a>

## DEV-2026-015 — Portal universal e entrega final controlada

Data de registro: 2026-12-11T03:16:13-03:00; data de recebimento não inferida. Origem: arquivo de solicitação anexado pelo usuário à conversa atual. Prompt completo disponível abaixo, sanitizado: endereço identificável omitido. Nenhum nome escolar ou credencial transcrito.

# DIPE 2026 — UNIVERSAL ACCESS & FINAL DELIVERY

## 1. ORDEM DE PRIORIDADE

Realizar uma alteração pontual e definitiva na arquitetura de autenticação do projeto DIPE 2026.

O usuário definiu expressamente que a experiência de utilização deverá possuir o menor nível possível de complexidade, considerando que o público-alvo inclui responsáveis com alfabetização funcional limitada e as próprias crianças de aproximadamente cinco anos.

A prioridade é concluir a entrega do produto existente, sem novos ciclos extensos de desenvolvimento.

## 2. NOVA ARQUITETURA OBRIGATÓRIA

Adotar um portal universal:

[endereço canônico omitido]

Esse será o mesmo endereço para todos os 26 alunos e seus responsáveis.

O código alfanumérico individual de quatro caracteres funcionará simultaneamente como identificador e credencial de acesso ao respectivo portfólio.

Fluxo definitivo:

1. Usuário abre o endereço universal.
2. Digita seus quatro caracteres.
3. Clica em Abrir memórias.
4. O sistema identifica o portfólio correspondente.
5. O portfólio individual completo é carregado.

Eliminar a obrigatoriedade de:

- Links individualizados.
- Fragmentos #invite.
- Tokens extensos na URL.
- QR Codes individuais.
- Matrícula.
- Data de nascimento.
- Nome de usuário.
- E-mail.
- Cadastro.
- Qualquer etapa adicional de autenticação.

Não aumentar o comprimento do código.

Não introduzir novas etapas de interação para o usuário.

## 3. REUTILIZAÇÃO DAS CREDENCIAIS EXISTENTES

Os 26 códigos alfanuméricos de quatro caracteres já foram gerados e conferidos.

Reutilizá-los integralmente, desde que permaneçam válidos e únicos.

Consultar os arquivos privados do ciclo DEV-2026-013 e o KIT_ENTREGA_PROFESSORA.

Não regenerar os códigos sem necessidade comprovada.

Aceitar letras maiúsculas e minúsculas indistintamente.

Preservar exatamente quatro caracteres.

## 4. ALTERAÇÕES TÉCNICAS

Inspecionar a implementação existente e aplicar somente as mudanças indispensáveis.

### D1 Database

Adaptar o mecanismo de identificação para localizar o portfólio correspondente exclusivamente ao código apresentado.

Utilizar consulta eficiente e verificadores protegidos no servidor, sem expor a relação de códigos ao frontend.

Garantir correspondência única entre código e portfólio.

### Worker / Pages Functions

Remover a dependência obrigatória do contexto #invite.

Implementar autenticação direta pelo código de quatro caracteres.

Preservar a criação de sessão e o acesso individual aos objetos privados no R2.

Reutilizar as limitações básicas de tentativas e os controles de sessão existentes, sem introduzir CAPTCHA obrigatório, segundo fator ou qualquer interação adicional.

### Frontend

Habilitar imediatamente o campo de entrada ao acessar o endereço universal.

O campo não deverá depender de convites, parâmetros ou fragmentos na URL.

Habilitar o botão Abrir memórias assim que os quatro caracteres forem preenchidos.

Permitir:

- Digitação natural.
- Conversão automática para maiúsculas.
- Colagem do código.
- Confirmação pela tecla Enter.
- Utilização em smartphones.

O cursor de carregamento deverá aparecer somente durante operações efetivamente em processamento.

Eliminar os textos:

- Abra o link que você recebeu para começar.
- Abra seu link e use o código recebido.

Substituí-los por uma orientação simples:

Digite o código que você recebeu da professora.

Para códigos incorretos, utilizar:

Confira seu código e tente novamente.

## 5. PRESERVAÇÃO INTEGRAL DO PRODUTO

Não modificar desnecessariamente:

- Identidade visual.
- Long Scroll Storytelling.
- Capas.
- Fotografias.
- Textos.
- Fundos.
- Animações.
- Transições.
- Elementos tridimensionais.
- Lightbox.
- Navegação.
- Modo leitura.
- Redução de movimento.
- Celebração final.
- Responsividade.
- PDFs individuais.

Não processar novamente os 26 portfólios.

Não reconstruir a infraestrutura.

Não criar outro projeto Cloudflare sem necessidade.

O domínio definitivo já está Active e operacional.

## 6. SIMPLIFICAÇÃO DO KIT DA PROFESSORA

Atualizar o kit privado de entrega controlada já gerado.

A professora deverá possuir uma ficha A4 contendo:

- Número sequencial.
- Nome completo do aluno.
- Código individual de quatro caracteres.
- Campo de confirmação de entrega.
- Data de entrega.

Incluir no cabeçalho o endereço universal:

[endereço canônico omitido]

Eliminar a necessidade de administrar 26 links diferentes.

Gerar uma mensagem universal para divulgação à turma:

Olá, famílias!

Preparamos com muito carinho um portfólio especial com as descobertas, conquistas e memórias das nossas crianças em 2026.

Para acessar, entre no endereço abaixo e digite o código de quatro caracteres recebido da professora.

[endereço canônico omitido]

Esperamos que gostem de reviver esses momentos especiais!

Manter os códigos individuais em documento privado, destinado exclusivamente à entrega controlada.

Não enviar mensagens automaticamente.

## 7. VALIDAÇÃO PONTUAL

Não repetir todas as suítes de testes anteriores.

Executar testes direcionados à alteração:

- Acesso pelo endereço universal.
- Campo de entrada imediatamente disponível.
- Código fictício válido.
- Código incorreto.
- Identificação correta do portfólio.
- Isolamento entre sessões.
- Carregamento das fotografias.
- Animações.
- Download do PDF.
- Logout.
- Acesso por smartphone.

Utilizar o ambiente de homologação existente para os testes fictícios.

Após aprovação, implantar a alteração no projeto de produção existente, sem enviar dados reais enquanto a autorização institucional de publicação estiver pendente.

## 8. PUBLICAÇÃO DEFINITIVA

Aproveitar o mecanismo de publicação em lote preparado anteriormente.

Preservar os 1.584 objetos, aproximadamente 466,47 MB, correspondentes aos 26 portfólios já processados.

Não reconstruir o pacote.

Confirmada a autorização institucional e de publicação pelo responsável, executar o procedimento definitivo de upload, ativação dos códigos e verificação dos 26 portfólios.

Não tornar o bucket R2 público.

Utilizar a infraestrutura existente, sem contratação adicional.

Não repetir processos já concluídos.

## 9. CRITÉRIOS DE CONCLUSÃO

O produto somente poderá ser considerado 100% funcional quando:

- O endereço universal estiver operacional.
- O campo de quatro caracteres estiver disponível.
- Os 26 códigos estiverem ativos.
- Os 26 portfólios reais estiverem publicados.
- Cada código carregar exclusivamente o portfólio correspondente.
- As animações estiverem funcionando.
- Os PDFs estiverem disponíveis.
- A experiência mobile estiver funcional.
- A ficha da professora estiver pronta e corresponder às credenciais ativas.

Distinguir claramente preparação, publicação e entrega.

## 10. EXECUÇÃO E FEEDBACK

Priorizar a velocidade de conclusão.

Não introduzir funcionalidades adicionais.

Não realizar refatorações amplas.

Não solicitar decisões triviais ao usuário.

Seguir os protocolos AIAD existentes, preservando o estado do projeto e realizando checkpoint Git seguro.

Gerar um único relatório consolidado em FEEDBACK_ATUAL:

UNIVERSAL_ACCESS_FINAL_REPORT.md

Informar:

- Alterações efetivamente realizadas.
- Testes aprovados.
- Quantidade de códigos ativos.
- Quantidade de portfólios publicados.
- Situação do domínio.
- Localização do kit atualizado da professora.
- Eventuais impedimentos.
- Próxima ação indispensável para concluir a publicação.

Não incluir credenciais nos relatórios de feedback.

Abrir automaticamente a pasta FEEDBACK_ATUAL.

A ordem é concluir o produto existente, simplificando sua utilização. Não iniciar outro projeto nem ampliar seu escopo.

A experiência final deverá ser suficientemente simples para que uma criança de cinco anos consiga acessar suas próprias memórias utilizando apenas quatro caracteres.

Escopo: alteração pontual de autenticação, homologação fictícia dirigida, atualização do kit e implantação vazia no projeto existente. Autorizado checkpoint Git seguro; push não autorizado. Publicação real continua condicionada às aprovações expressas/institucionais/externas existentes. Risco aceito na decisão de produto: quatro caracteres como única credencial têm baixa entropia; limites não equivalem à proteção do antigo par link secreto/código.

Base `b80ef1de8b11ea4cefdf4a71697f3e32c936df85`; árvore inicial modificada somente pelos dois documentos de DEV-2026-014; preservar esse histórico no checkpoint. Critérios: código isolado identifica corretamente, sessões e recursos privados preservados, 26 códigos intactos, pacote real sem reconstrução, nenhuma publicação real antes de aprovação.

[Validação](VALIDACAO.md#dev-2026-015)


### DEV-2026-015 — Resultados efetivamente observados — 2026-12-11T03:36:26-03:00

IMPLEMENTADO: sim. Portal Cloudflare existente aceita código de quatro caracteres isolado, sem convite/contexto obrigatório. Tabela D1 aditiva `universal_codes` com HMAC no servidor e correspondência única por realm/código e realm/sujeito. Reutilizados os convites revogáveis/expiráveis e sessões existentes; R2 permanece privado, sem alteração de exposição. Formulário inicial de quatro caracteres habilitado, botão liberado após quatro, maiúsculas/colagem/Enter/mobile; cursor de espera somente no processamento. Nenhuma alteração no renderer ou processamento dos 26 portfólios. Controlador de publicação incorpora lookup idempotente após aprovação e consulta a branch Production existente, sem supor nome.

TESTADO: sim, APROVADO em quatro testes pytest dirigidos distintos: ciclo transacional Worker/isolamento/expiração/revogação/limites; bloqueio de publicação real antes da rede; derivação HMAC idempotente sem alterar código e rejeição de colisão; HTML inicial universal e seleção de branch existente. Primeira dupla: 2 passed/2.81 s; guarda de publicação reconferida após mudança de branch: 1 passed/0.07 s; dupla nova: 2 passed/0.42 s. Não somar como cinco testes distintos. `src.validate` não executado porque este invocaria a suíte completa, vedada expressamente nesta solicitação; evidência dirigida preservada separadamente sem sobrescrever a suíte histórica.

HTTP/NAVEGADOR AUTOMATIZADO: APROVADO, 45 verificações remotas com os dois portfólios fictícios na homologação: endereço sem fragmento, campo imediato, erro simples, minúsculas/colagem/Enter, identificação, 13 capítulos, fotografias/lightbox, animações, celebração, leitura/redução de movimento, PDF original com SHA-256/13 páginas, isolamento simultâneo nos dois sentidos, no-store e logout. Mobile emulado Chromium 390x844 touch; desktop 1366x900. Não equivale a revisão humana nem teste em aparelho físico. APROVADO, 8 verificações no domínio definitivo: HTTPS/markup da aplicação, hashes JS/CSS, entrada mobile imediata, código fictício não atravessa realm, recursos privados anônimos 401 e endereço sem parâmetros. Domínio Active conforme operador; HTTPS funcional verificado independentemente, painel não acessado. Script preexistente Cloudflare Insights é injetado no HTML do domínio; única diferença além de espaço, não introduzido nem configurado nesta intervenção; revisão institucional deve considerar a configuração existente.

Correções observadas: primeira publicação da homologação em branch `production` gerou Preview e não atualizou o endereço principal. Metadados confirmaram Production na branch `staging`; implantação corrigida e verificada. Produção usa sua branch Production existente `production`. Uma asserção inicial de igualdade byte a byte do HTML canônico foi ajustada após identificar injeção conhecida de métricas e espaço; o restante do markup é idêntico, JS/CSS com hash exato. Primeiro acesso ao backup do kit atingiu arquivo temporário do Excel; temporários excluídos da cópia. A planilha aberta impediu retirar a relação antiga; usuário confirmou fechamento, substituição concluída com arquivo anterior preservado e hashes conferidos. Não houve perda de documentos.

HOMOLOGADO TECNICAMENTE: sim, somente dados fictícios. VALIDAÇÃO MANUAL: parcial pelo agente no layout sintético da ficha; nenhuma nova aprovação humana de acesso, PDF real, Excel ou aparelho físico. Kit atual privado: ficha A4 vertical única com endereço universal e os mesmos 26 códigos, mais mensagem universal exata; anteriores arquivados. Status de entrega não liberado. Datas vazias, 26 correspondências preservadas. Nenhuma mensagem enviada.

CONTAGENS D1 verificadas: homologação = dois códigos ativos e dois portfólios fictícios publicados; produção = zero sujeitos, zero mapeamentos de código, zero portfólios reais publicados. PREPARADO: 26 códigos reais originais e pacote de 1.584 objetos/466.467.239 bytes; lista de objetos e ativações byte-equivalente em JSON à preparação anterior, sem reconstrução. Fontes não foram reprocessadas; não há alegação de novo recálculo de hash dos 466 MB nesta intervenção. Novo frontend altera apenas o inventário público/hash do plano; autorizações continuam falsas, vinculadas ao plano atualizado. Dry-run de Worker aprovado em ambos os ambientes. Implantado apenas portal vazio em produção.

PENDENTE: aceite humano do fluxo e aprovações expressa/institucional/tratamento/transferência internacional/segurança externa para o modelo atual, antes do upload real e distribuição. BLOQUEADO: publicação e entrega reais enquanto essas condições faltarem. Quatro caracteres como única credencial têm menos de 20 bits; HMAC e limites reduzem riscos específicos, mas não restituem a proteção do link secreto anterior. Quem souber/adivinhar um código válido acessa seu portfólio; isso exige aceitação na revisão externa/institucional. Não declarar 100%.

Git: base anterior `b80ef1de8b11ea4cefdf4a71697f3e32c936df85`; checkpoint pré-implementação `0d4043c`, preservando documentação pendente de DEV-2026-014. Na data desta observação, árvore modificada com implementação/documentação testada; commit final ainda pendente, push não autorizado. Arquivos rastreados alterados: README.md; cloudflare/paired-schema.sql, paired-worker.js, production.py; web/access.js, app.js, app.css; tests/paired_access_harness.mjs, test_paired_access.py; docs/PAIRED_PRODUCTION_ACCESS.md, SECURITY.md, HISTORICO_PROMPTS.md, VALIDACAO.md. Âncoras explícitas DEV-2026-014/015 corrigidas sem remover histórico. Privacidade dos textos rastreados, unicidade de IDs/âncoras, referências recíprocas, hashes do kit/inventário público, ausência de novos não ignorados e diff --check aprovados. Evidências e geradores em diretório privado ignorado. Nenhum recurso criado além da tabela aditiva; sem novos projetos, serviço pago, recurso excluído, credencial regenerada ou push. Mission Control técnico distingue os estados, sem marcar aprovações humanas.


### DEV-2026-015 — Checkpoint local verificado — 2026-12-11T03:37:45-03:00

APROVADO: commit local de implementação `9d47e8d3316076b456c8ff789569602cb6b7c92d`, registrado em 2026-12-11T03:37:12-03:00, contém os 13 arquivos de implementação/testes/documentação auditados. Árvore limpa após o commit, nenhum novo arquivo não ignorado e nenhum push. Nenhum artefato privado foi incluído. Este adendo é documental e não representa nova execução de testes; os resultados dirigidos, HTTP e navegador acima permanecem individualmente datados.

IMPLEMENTADO: sim; TESTADO: sim dirigido; HOMOLOGADO TECNICAMENTE: dois portfólios fictícios; VALIDADO MANUALMENTE: parcial pelo agente, sem aceite humano; PENDENTE/BLOQUEADO: publicação e entrega reais até aprovações; PUBLICADO: portal universal vazio em produção, zero portfólios reais. Os 26 códigos e o pacote de 1.584 objetos continuam preparados localmente. O relatório consolidado privado registra o HEAD documental final após sua criação, evitando hash autorreferente neste commit. A pasta de feedback será aberta conforme solicitação, com resultado de janela registrado separadamente. Nenhuma alegação de 100% ou envio ao GitHub.


<a id="dev-2026-016"></a>

## DEV-2026-016 — Final release: cache e conferência de liberação

Data de registro: 2026-12-11T03:54:28-03:00; recebimento não inferido. Origem: solicitação explícita na conversa. Prompt completo disponível abaixo; sem dados pessoais ou credenciais a omitir.

# DIPE 2026 — FINAL RELEASE

O teste humano da interface universal foi aprovado no navegador anônimo.

O campo de quatro caracteres está disponível, o botão Abrir memórias funciona e a mensagem de código inválido é exibida corretamente.

No navegador convencional, anteriormente, ainda era apresentada a versão antiga da autenticação, provavelmente por cache.

Proceder exclusivamente com as seguintes atividades:

1. Verificar e corrigir eventual persistência de cache desatualizado, garantindo que novos visitantes recebam a versão universal da aplicação.
2. Confirmar a autenticação completa com uma credencial fictícia válida.
3. Conferir o estado do pacote definitivo dos 26 portfólios e das respectivas credenciais.
4. Conferir as condições de liberação presentes em approval-required.json, indicando objetivamente o que ainda depende de aprovação humana.
5. Deixar preparado o comando definitivo de publicação em lote, com retomada automática e validação posterior dos 26 portfólios.
6. Após a autorização efetiva, executar a publicação e verificar a correspondência entre todos os códigos, portfólios e PDFs.
7. Confirmar que o kit da professora corresponde às credenciais efetivamente ativadas.

Não reconstruir os portfólios.
Não alterar a identidade visual.
Não modificar a arquitetura de autenticação.
Não aumentar o código de quatro caracteres.
Não repetir testes extensos desnecessariamente.
Não contratar serviços adicionais.
Não simular aprovações pendentes.

Priorizar a conclusão definitiva do produto.

Gerar um único relatório FINAL_RELEASE_REPORT.md em FEEDBACK_ATUAL, sem exposição de credenciais.

Seguir os protocolos AIAD existentes.

Objetivo/aceitação: corrigir somente entrega de cache, confirmar um acesso fictício completo, conferir arquivos/credenciais/kit e condições de publicação, preparar execução retomável. Interface humana aprovada pelo operador (campo/botão/erro em janela anônima); não confundir com aceite humano dos 26 portfólios ou aprovação institucional/externa. Publicação real depende de autorização efetiva ausente nesta mensagem. Arquitetura de autenticação e portfólios devem permanecer intactos. Base `48de138f8be2ffc43481af5b1811c519fd9a8043`; árvore inicialmente limpa. Não há autorização explícita de commit ou push nesta solicitação; manter entrega local e preservar estado.

[Validação](VALIDACAO.md#dev-2026-016)


### DEV-2026-016 — Cache, pacote e condições finais observados — 2026-12-11T04:04:40-03:00

IMPLEMENTADO: sim para cache/entrega. Alterados somente `cloudflare/pages-entry.js` (no-store, max-age=0 e diretivas CDN para HTML/JS/CSS públicos) e `cloudflare/production.py` (URLs de app.js/access.js/app.css com versão SHA-256 do conteúdo), além de dois testes e rastreabilidade. Fontes de autenticação, aparência, arte, conteúdo e PDFs individuais não foram alteradas. O cache max-age=14400 medido no domínio tornou-se no-store após implantação. Cabeçalhos não podem apagar código já executando numa aba antiga; uma recarga normal busca o shell novo e as novas chaves de cache. Nenhuma limpeza de perfil real ou cookie do operador foi realizada.

TESTADO: APROVADO, dois testes pytest dirigidos, 2 passed/3.12 s: fallback privado continua negado e headers do shell/JS/CSS não armazenam; URLs geradas correspondem ao hash dos conteúdos. APROVADO, 24 verificações pontuais remotas na homologação existente: sete caminhos com no-store, hashes JS/CSS com e sem versão, duas visitas consecutivas em perfil Chromium persistente dedicado, campo imediato, sem convite, login válido com uma credencial fictícia, identidade/sujeito corretos, 13 capítulos, fotografia/lightbox, PDF original com hash/13 páginas e logout. APROVADO, 18 verificações no domínio definitivo: cabeçalhos, hashes, duas visitas no mesmo perfil dedicado e produção anônima 401. Não equivale à inspeção do perfil convencional real do operador nem teste físico em smartphone. Não repetidas suítes extensas; `src.validate` não chamado por executar a suíte completa, vedada no pedido. Histórico de testes não reclassificado como execução atual. Dry-run e Pages deploy aprovados em ambos os projetos existentes, branches Production previamente confirmadas. Sem mudanças de esquema/mapeamento D1, sem upload de releases ao R2; autenticação fictícia usa naturalmente sessões/contadores existentes.

PACOTE: APROVADO, leitura e SHA-256 efetivamente recalculados de todos os 1.584 arquivos/466.467.239 bytes, sem reconstrução; 26 manifestos/sujeitos/versões conferidos com cadastro e mapa local; 26 PDFs com hash/13 páginas/capa correspondente; 26 códigos originais únicos, formato quatro, não expirados e verificadores HMAC consistentes. Credenciais privadas originais byte a byte inalteradas. Ficha da professora inalterada, corresponde às 26 credenciais preparadas, endereço universal e rótulo não liberado preservados. D1 remoto: produção tem zero sujeitos e zero mapeamentos de código; homologação mantém dois fictícios. NÃO TESTADO/BLOQUEADO: correspondência da ficha com credenciais reais efetivamente ativadas, pois ativação real ainda não ocorreu.

VALIDADO MANUALMENTE: sim pelo operador para interface universal em janela anônima (campo, botão, erro), conforme mensagem atual. Não ampliado para aceite dos 26 portfólios, revisão independente ou conformidade institucional. `approval-required.json`: cinco indicadores continuam falsos e referências de evidência vazias. Hash do plano foi atualizado exclusivamente por mudança no inventário público; flags não foram modificadas. Publicação expressa, tratamento institucional, transferência internacional, segurança externa do modelo quatro caracteres e aceite humano dos 26 conteúdos/PDFs permanecem pendentes; autorização efetiva de upload real não foi dada nesta mensagem.

PREPARADO: comando privado `PUBLICAR_LOTE_26.ps1`, com verificação de cinco condições/hash/referências antes de rede, três tentativas limitadas retomando o diário existente e verificações SHA no R2; controlador existente verifica os 26 códigos/sujeitos/objetos/PDFs/isolamento/logout após ativação. Se houver rollback por falha de validação, a automação para em segurança, sem reativar silenciosamente. `CONFIRMAR_KIT_ATIVADO.py` confere, após sucesso, os 26 lookups/versões realmente ativos no D1 e a ficha privada. Os dois foram testados para bloquear com as aprovações ausentes, antes de operações reais; fluxo futuro de upload/retry/ativação não foi executado nem simulado como aprovado. Nova conferência remota de kit permanece pendente. Nenhuma mensagem enviada.

Mission Control técnico: IMPLEMENTADO sim (cache e comando); TESTADO sim dirigido; HOMOLOGADO TECNICAMENTE sim fictício; PUBLICADO somente shell atualizado vazio em produção e fictícios já existentes; PENDENTE/BLOQUEADO publicação real e kit versus ativação até aprovação efetiva. Não considerar 100%. Sem novos projetos, contratos, bucket público ou arquitetura de autenticação diferente.

Base/HEAD `48de138f8be2ffc43481af5b1811c519fd9a8043`; árvore atual modificada em seis arquivos rastreados (pages-entry.js, production.py, dois testes, dois documentos de rastreabilidade). Sem autorização específica de novo commit/push neste pedido; entrega local sem novo commit/push, com patch privado e base para recuperação. Nenhum não ignorado adicional. Artefatos privados de publicação, relatórios/evidências e perfis de navegador ficam ignorados. APROVADO: privacidade de textos rastreados, unicidade de ID/âncora/referências recíprocas, diff --check e hashes do bundle. Feedback anterior preservado com SHA-256 antes de atualizar a vista para o único FINAL_RELEASE_REPORT.md.


<a id="dev-2026-017"></a>

## DEV-2026-017 — Publicação definitiva autorizada

Registro 2026-12-11T04:31:00-03:00; horário de recebimento não inferido. Origem: solicitação explícita na conversa atual. Prompt completo disponível abaixo; domínio identificável omitido, nenhum nome escolar/credencial transcrito.

# DIPE 2026 — PUBLICAÇÃO DEFINITIVA IMEDIATA

PRIORIDADE MÁXIMA: concluir a publicação dos 26 portfólios reais.

O responsável pelo projeto autorizou expressamente a publicação e informou que já existem documentos institucionais em papel, embora não estejam disponíveis para digitalização neste momento.

A interface universal foi validada manualmente no Brave e no Edge.

O comando PUBLICAR_LOTE_26.ps1 foi executado, mas interrompido pelas cinco condições registradas no arquivo approval-required.json.

## ORDEM DE EXECUÇÃO
1. Inspecionar o bloqueio do publicador.
2. Simplificar o procedimento de aprovação, eliminando exigências documentais e etapas adicionais introduzidas exclusivamente pelos prompts de desenvolvimento, desde que não sejam requisitos institucionais aplicáveis.
3. Registrar a autorização expressa do responsável pelo projeto. Caso alguma confirmação institucional indispensável ainda esteja pendente, solicitar somente a confirmação objetiva necessária, sem exigir digitalização de documentos.
4. Não declarar como realizadas auditorias ou aprovações que não ocorreram.
5. Confirmar que os mecanismos existentes de limitação de tentativas, isolamento dos portfólios e armazenamento privado permanecem funcionais.
6. Executar a publicação definitiva assim que as condições indispensáveis estiverem satisfeitas.
7. Enviar os 1.584 arquivos já preparados, aproximadamente 466,47 MB.
8. Ativar os 26 códigos de quatro caracteres.
9. Validar a correspondência entre cada código, portfólio e PDF.
10. Conferir o kit definitivo da professora.
11. Abrir automaticamente o portal definitivo no navegador para o teste humano.
12. Informar objetivamente o resultado da publicação.

## RESTRIÇÕES
- Não reconstruir os portfólios.
- Não redesenvolver a aplicação.
- Não alterar a identidade visual.
- Não modificar o fluxo universal de autenticação.
- Não aumentar o comprimento dos códigos.
- Não criar novos recursos Cloudflare.
- Não contratar serviços adicionais.
- Não repetir suítes completas de testes desnecessariamente.
- Não introduzir novas exigências operacionais.
- Não expor credenciais nos logs ou relatórios.

Utilizar o publicador existente, com concorrência, retomada automática e rollback.

## RESULTADO ESPERADO
- Portal universal operacional.
- 26/26 portfólios reais publicados.
- 26/26 códigos ativos e funcionais.
- Fotografias, animações e PDFs disponíveis.
- Kit da professora correspondente às credenciais ativas.

Endereço definitivo: [domínio identificável omitido].

Gerar exclusivamente o relatório PUBLICATION_RESULT.md em FEEDBACK_ATUAL.

Seguir os protocolos AIAD existentes.

A prioridade absoluta desta intervenção é entregar o produto funcional, aproveitando integralmente o trabalho já realizado, sem ampliar novamente o escopo.

Autorização expressa do responsável registrada como declaração do usuário. Existência de documentos institucionais em papel informada, sem afirmar leitura/auditoria desses documentos. Solicitada uma única confirmação objetiva sobre autorização institucional do conteúdo/modelo quatro caracteres e armazenamento na América do Norte; resposta ainda pendente nesta data de registro. Aprovação de interface Brave/Edge é relato humano; não equivale a auditoria de segurança externa nem a revisão humana integral dos 26 conteúdos. Retirar gates de auditoria externa/aceite integral introduzidos em prompts, sem marcá-los como realizados; preservar autorização efetiva, confirmação institucional e vínculo técnico ao plano. Escopo restrito a condições de liberação e execução/validação do lote existente, sem novo produto, recurso, código ou processamento de portfólios.

Base `48de138f8be2ffc43481af5b1811c519fd9a8043`, árvore inicial com seis arquivos modificados de DEV-2026-016, preservados. Sem nova autorização explícita de commit/push; guardar patch privado.

[Validação](VALIDACAO.md#dev-2026-017)


### DEV-2026-017 — Confirmação institucional recebida — 2026-12-11T04:32:59-03:00

O responsável confirmou expressamente autorização institucional para publicação online de fotos/textos/PDFs dos 26 alunos, acesso pelo código individual de quatro caracteres e armazenamento Cloudflare na América do Norte. Declaração recebida na conversa; existência de documentos em papel relatada, sem exigir digitalização nem afirmar inspeção. Condições de autorização expressa, tratamento institucional e transferência confirmadas para o plano atual. Auditoria independente e aceite humano integral não realizados/não alegados; continuam falsos como metadados históricos e foram removidos apenas do gate técnico por ordem atual do usuário. A publicação poderá iniciar após conferência pontual dos controles existentes.


### DEV-2026-017 — Publicação real e correspondência verificadas — 2026-12-11T05:16:43-03:00

IMPLEMENTADO: sim. Gate técnico exige somente autorização expressa, confirmação institucional do tratamento e da transferência/armazenamento na América do Norte, vinculadas ao plano exato; confirmação objetiva recebida na conversa antes do envio. Sem exigir digitalização ou lista documental. Auditoria independente e aceite humano integral dos 26 conteúdos não realizados/não alegados, mantidos falsos como histórico e retirados do bloqueio técnico pela ordem atual. Interface Brave/Edge validada conforme operador. Arquitetura, código de quatro caracteres, identidade, portfólios e PDF individuais preservados.

TESTADO: APROVADO, três testes dirigidos, 3 passed/1.31 s: declaração responsável/institucional sem auditoria fabricada, vínculo de hash e rejeição de ausência de aprovação antes da rede; Worker real com SQLite transacional para sessões, isolamento, expiração/revogação e limites. APROVADO em conferência remota pré-publicação com dois fictícios: login/sessão, fotografia/checksum, isolamento nos dois sentidos, HTML privado negado, no-store, logout e backoff 429. R2 consultado: URL gerenciada pública desativada e nenhum domínio público customizado. Nenhuma suíte completa repetida.

PUBLICADO E VERIFICADO: 1.584/1.584 objetos, 466.467.239 bytes, hashes confirmados pelo upload/checksums R2; concorrência e diário retomável do publicador existente. Ativação efetuada somente após objetos confirmados. Aceitação remota completa de 26/26 credenciais originais: sujeito/manifesto correto, arquivos/PDFs com SHA-256, isolamento e logout em todos os 26. 1558 recursos privados conferidos via API, excluindo os 26 marcadores completos já verificados no upload. D1 confirma exatamente os 26 lookups/sujeitos/versões esperados. Não foi necessário reconstruir ou alterar o pacote. Plano e credenciais continuam byte a byte iguais à base desta intervenção.

APROVADO em navegador automatizado com um portfólio real, sem screenshot nem credencial em saída: acesso universal em celular emulado, nome correto, 13 capítulos, capa/fotografia carregadas, animações existentes, download PDF com hash original e logout. Não equivale a auditoria independente nem nova inspeção humana dos conteúdos. Os outros 25 foram verificados pelo controlador remoto completo. Regras de autenticação/isolamento/cache privado não foram alteradas pelo ajuste da liberação.

KIT: ficha privada A4 conferida com 26 credenciais realmente ativas no D1 e validação remota completa de PDFs; códigos originais preservados. Somente rótulo/instrução de entrega da ficha e mensagem universal atualizados para publicação validada/entrega controlada, sem regerar portfólios. Kit anterior arquivado com hash; mensagem não enviada automaticamente. Portal universal aberto localmente para novo teste humano, resultado da abertura registrado no feedback.

Mission Control: IMPLEMENTADO sim; TESTADO sim dirigido e remoto; HOMOLOGADO TECNICAMENTE sim; PUBLICADO 26/26 reais, códigos 26/26 e PDFs 26/26; VALIDADO MANUALMENTE interface Brave/Edge pelo operador, novo teste humano pós-publicação pendente; auditoria independente não realizada. Nenhuma aprovação inexistente foi marcada como realizada. Sem novo projeto, recurso Cloudflare, serviço pago ou mudança da interface.

Base/HEAD `48de138f8be2ffc43481af5b1811c519fd9a8043`; preservadas seis alterações locais de DEV-2026-016, acrescidas somente do ajuste de liberação, teste e documentação. Sem novo commit/push autorizado neste pedido; árvore modificada e patch privado preservado. Arquivos alterados no conjunto local: README.md; cloudflare/pages-entry.js, production.py; tests/test_cloudflare_staging.py, test_paired_access.py; docs/PAIRED_PRODUCTION_ACCESS.md, SECURITY.md, HISTORICO_PROMPTS.md, VALIDACAO.md. Nenhum arquivo adicional não ignorado. Privacidade dos textos rastreados, unicidade de ID/âncora, referências recíprocas, diff --check e hashes do bundle aprovados. Relatórios e registros originais preservados em arquivo privado; único relatório corrente PUBLICATION_RESULT.md sem credenciais. PENDENTE: teste humano adicional após abrir portal e distribuição manual controlada; nenhuma mensagem enviada.


<a id="dev-2026-018"></a>

## DEV-2026-018 — Mobile animation hotfix

Registro 2026-12-11T16:26:53.746250-03:00; recebimento não inferido. Origem: solicitação explícita em arquivo anexado à conversa; prompt completo disponível sanitizado abaixo. As três capturas citadas não estão disponíveis no anexo recebido (somente texto). Base `48de138f8be2ffc43481af5b1811c519fd9a8043`; nove arquivos previamente modificados preservados em patch e cópias privadas. Autorizados checkpoints Git e implantação incremental neste pedido; push não solicitado.

# DIPE 2026 — MOBILE ANIMATION HOTFIX

## 1. CONTEXTO OPERACIONAL

O projeto DIPE 2026 — Memórias que florescem — encontra-se publicado e operacional em produção.

Endereço definitivo:
[domínio identificável omitido]

Estado atual:

- 26 portfólios reais publicados.
- 26 códigos de acesso ativos.
- 1.584 objetos armazenados na Cloudflare.
- Autenticação universal de quatro caracteres funcional.
- QR Code funcional.
- Teste humano em smartphone físico realizado com sucesso.
- Infraestrutura R2, D1 e Pages operacional.

Estamos na fase de refinamento pós-implantação.

## 2. DEFEITO IDENTIFICADO

Durante o teste em um iPhone físico, identificou-se uma anomalia visual nos elementos gráficos dinâmicos presentes ao longo do Long Scroll Storytelling.

Diversos objetos animados apresentam um recorte vertical abrupto no lado direito, inclusive quando estão posicionados no interior da área visível da tela.

O comportamento foi identificado principalmente nos seguintes elementos:

- Microscópio.
- Catavento.
- Abelhas.
- Balões.
- Estrelas.
- Elementos decorativos da celebração final.
- Outros artefatos gráficos animados.

No computador, essa anomalia não havia sido identificada.

Utilizar as três capturas de tela anexadas como evidências visuais do problema.

## 3. OBJETIVO PRINCIPAL

Eliminar integralmente os recortes indevidos dos elementos gráficos animados em dispositivos móveis, preservando sua aparência, transparência, movimento, trajetória e qualidade gráfica.

Os objetos devem permanecer visualmente íntegros durante toda a animação, exceto quando sua trajetória determinar uma saída natural pelos limites reais da tela.

A correção deverá ser sistêmica, contemplando todos os elementos que utilizam o mesmo mecanismo de renderização, e não somente aqueles presentes nas capturas.

## 4. INVESTIGAÇÃO TÉCNICA

Inspecionar objetivamente:

- Overflow dos elementos e contêineres ancestrais.
- Overflow hidden e overflow clip.
- Bounding boxes.
- Dimensionamento responsivo.
- CSS transforms.
- Transform origin.
- Clip-path.
- Máscaras.
- Object-fit e object-position.
- Contenção de elementos.
- Dimensões das camadas de animação.
- Contextos de empilhamento.
- Composição gráfica acelerada por GPU.
- Particularidades do Safari/WebKit.
- Limites das trajetórias.
- Integridade das imagens originais e de seus canais alfa.
- Eventuais recortes introduzidos no processamento dos assets.

Identificar a causa raiz antes de implementar alterações.

Não presumir que o problema esteja exclusivamente no CSS.

Evitar soluções paliativas que apenas ocultem o defeito.

## 5. REQUISITOS DA CORREÇÃO

A solução deverá:

- Preservar a integridade visual dos objetos animados.
- Funcionar em smartphones Android e iOS.
- Preservar a experiência desktop.
- Impedir rolagem horizontal indesejada.
- Preservar a fluidez das animações.
- Manter o desempenho da aplicação.
- Preservar o posicionamento relativo dos elementos.
- Respeitar a opção Menos movimento.
- Preservar o Modo leitura.
- Manter a celebração final funcional.

Aplicar a correção na camada compartilhada de renderização sempre que tecnicamente possível.

## 6. RESTRIÇÕES ABSOLUTAS DE ESCOPO

NÃO:

- Reconstruir os 26 portfólios.
- Reprocessar as fotografias dos alunos.
- Reenviar integralmente os 1.584 objetos ao R2.
- Regenerar os PDFs.
- Modificar os códigos de acesso.
- Alterar a autenticação.
- Alterar o banco D1.
- Alterar o domínio definitivo.
- Alterar o QR Code.
- Criar novos serviços Cloudflare.
- Contratar recursos adicionais.
- Redesfigurar a identidade visual.
- Introduzir funcionalidades não solicitadas.
- Executar novamente testes extensos sem relação com a intervenção.
- Indisponibilizar desnecessariamente o ambiente de produção.

Se a causa raiz estiver nos próprios assets, corrigir e substituir somente os arquivos comprovadamente afetados.

## 7. VALIDAÇÃO COMPUTACIONAL

Utilizar Playwright, já disponível no ambiente de desenvolvimento.

Realizar testes direcionados utilizando Chromium e WebKit.

Resoluções representativas, em pixels CSS:

- 320 × 568.
- 360 × 800.
- 375 × 812 — referência do iPhone XR.
- 390 × 844.
- 414 × 896.
- 768 × 1024.
- Desktop.

Verificar os objetos em diferentes instantes de suas animações, evitando considerar apenas um frame estático como evidência suficiente.

Validar especialmente:

- Integridade dos objetos durante o movimento.
- Ausência de recortes verticais indevidos.
- Ausência de rolagem horizontal.
- Transições entre capítulos.
- Celebração final.
- Compatibilidade com desktop.
- Funcionamento do modo de movimento reduzido.

Priorizar testes com fixtures e portfólios fictícios quando suficientes.

Distinguir validação computacional via WebKit emulado de validação operacional em um iPhone físico.

## 8. IMPLANTAÇÃO INCREMENTAL

Realizar checkpoint Git seguro antes da intervenção, conforme o DCP do AIAD.

Identificar a versão atualmente implantada e preservar uma referência de rollback.

Após a aprovação dos testes direcionados:

1. Implantar somente os componentes modificados.
2. Utilizar o projeto Cloudflare de produção existente.
3. Preservar os dados e objetos não afetados.
4. Garantir o versionamento adequado dos arquivos modificados para evitar cache desatualizado.
5. Verificar o funcionamento do domínio definitivo.
6. Confirmar que os 26 portfólios continuam disponíveis.
7. Confirmar que os códigos existentes permanecem válidos.
8. Realizar checkpoint final conforme os protocolos AIAD.

Não interromper o acesso dos responsáveis durante a intervenção, salvo necessidade técnica comprovada.

Caso a implantação apresente regressão funcional, restaurar a versão anterior.

## 9. CRITÉRIOS DE ACEITAÇÃO

A intervenção será considerada computacionalmente aprovada quando:

- A causa raiz estiver identificada.
- Os recortes indevidos estiverem eliminados nos testes direcionados.
- As animações permanecerem funcionais.
- Não houver rolagem horizontal indesejada.
- A experiência desktop estiver preservada.
- Os 26 portfólios continuarem disponíveis.
- Nenhuma credencial tiver sido alterada.
- Os PDFs permanecerem acessíveis.
- O domínio definitivo continuar operacional.

A homologação operacional final ocorrerá mediante teste humano no iPhone físico.

Não declarar esse último teste como concluído antes de sua realização efetiva.

## 10. RELATÓRIO E FEEDBACK

Gerar um único relatório:

`MOBILE_ANIMATION_HOTFIX.md`

Salvar em:

`FEEDBACK_ATUAL`

O relatório deverá apresentar:

- Causa raiz identificada.
- Arquivos modificados.
- Solução implementada.
- Elementos gráficos corrigidos.
- Resoluções testadas.
- Resultados dos testes Chromium e WebKit.
- Evidências visuais de antes e depois, quando disponíveis.
- Situação da implantação.
- Situação dos 26 portfólios.
- Checkpoint Git.
- Referência para rollback.
- Eventuais limitações.
- Próxima ação humana necessária.

Abrir automaticamente a pasta FEEDBACK_ATUAL ao término da execução.

Seguir integralmente os protocolos AIAD existentes.

## 11. DIRETRIZ FINAL

Esta intervenção é um HOTFIX VISUAL, não um novo ciclo de desenvolvimento do produto.

Priorizar precisão, agilidade, estabilidade e preservação integral do trabalho já realizado.

Investigar, corrigir, testar e implantar.

Não ampliar o escopo.

[Validação](VALIDACAO.md#dev-2026-018)


### DEV-2026-018 — Correção compartilhada e produção verificada — 2026-12-11T16:59:24-03:00

Causa raiz: superfícies internas com `overflow:hidden` (`artistic-slot`, campo/coda e celebração), combinadas à perspectiva CSS e aos descendentes transformados. No WebKit em viewport 375 × 812, a captura sintética anterior mostra cortes verticais no catavento e kit de ciências dentro da tela; a posterior mostra as silhuetas completas. Medição de 16 fases em 13 capítulos registrou 428 interseções com recortes internos no WebKit 375 e nenhuma no Chromium 375. Em desktop, WebKit registrou 832 e Chromium 46; são ocorrências geométricas por fase, não contagens de objetos distintos. Não se atribui defeito exclusivo ao CSS sem análise dos assets: os 21 arquivos originais passaram no teste de hashes, dimensões e alfa; kit e abelha também foram inspecionados visualmente. Nenhum asset foi modificado. As três capturas do usuário não vieram no anexo; evidências produzidas são exclusivamente sintéticas.

IMPLEMENTADO: sim. `web/app.css`: retirar clipping dos quatro contêineres decorativos e do story; concentrar `overflow:clip` na experiência inteira, cuja largura acompanha a viewport. Posições, tamanhos declarados, transparência, sombras, perspectiva, keyframes e trajetórias não foram alterados. Nenhum JS ou serviço novo. O recorte no limite real da tela continua natural. `tests/test_mobile_animation.py`: fixture HTTP isolada, 13 capítulos fictícios, todos os 21 assets, campo/coda, fases determinísticas e celebração. Primeiras tentativas do harness falharam por rota HTML ampla e restauração de sessão anterior ao carregamento do registry; corrigida a fixture para rota exata e login fictício pelo fluxo existente, sem alterar a autenticação da aplicação.

TESTADO: APROVADO — `python -m pytest tests/test_paired_access.py tests/test_cloudflare_staging.py -q`: 10 passed / 3.16 s, antes do hotfix; `python -m pytest tests/test_v53.py::test_art_registry_hash_alpha_and_types -q`: 1 passed / 5.20 s. APROVADO — coleta anterior dirigida em 375 e 1440, Chromium/WebKit: quatro casos em modo de medição (205.81 s), cortes anteriores registrados, sem interpretá-los como aprovação visual. APROVADO — `python -m pytest tests/test_mobile_animation.py -q -x --junitxml=outputs/mobile-animation-DEV-2026-018/directed.xml`: 14/14 combinações, 320×568, 360×800, 375×812, 390×844, 414×896, 768×1024 e 1440×900, em Chromium/WebKit. 2.912 fases de capítulo e 98 instantes adicionais de celebração; zero interseções com recortes internos, zero rolagem horizontal, movimentos funcionais, leitura, Menos movimento e preferência do sistema aprovados. XML e JSONs privados preservados. `src.validate` NÃO EXECUTADO por repetir toda a suíte, fora da restrição deste pedido; nenhum resumo anterior foi reclassificado como atual. Não é teste de hardware iOS/Android nem medição de FPS em aparelho físico.

HTTP/IMPLANTAÇÃO: APROVADO. Preservados bundles e IDs dos deployments anteriores; preparação e dry-run com mesmos projetos/branches. Deploy Pages incremental em homologação e produção, somente app.css e referência de hash no index.html diferentes. O CDN recebe o bundle completo para deduplicação, sem reenviar os 1.584 objetos privados ao R2. Worker e autenticação byte a byte preservados. Nenhuma alteração de esquema, código de acesso, mapeamento ou ativação no D1; logins de verificação criam/revogam sessões e atualizam contadores normais. Domínio definitivo HTTP 200, HTML no-store, CSS com e sem versão igual ao SHA-256 local novo. Homologação: 2/2 fictícios/PDFs e frontend em Chromium/WebKit. Produção: 26/26 códigos originais com login, manifesto/sujeito/SHA-256, 13 capítulos, PDF/SHA-256 original, logout e negação anônima. Verificação espaçada para respeitar limites existentes. Arquivos privados de credenciais, plano e aprovações inalterados antes/depois. Sem reconstrução, fotografias, PDF, QR Code, domínio, recursos ou contratos novos. Rollback automático preparado para falha pós-deploy; não acionado.

VALIDADO MANUALMENTE: parcial, inspeção visual pelo agente de capturas sintéticas WebKit/Chromium; não é aceite humano nem teste físico. PENDENTE: homologação humana do hotfix no iPhone físico; nenhum teste físico final alegado. Desempenho: sem novos objetos, observers, timers ou animações; benchmark em hardware NÃO TESTADO. BLOQUEADO: não para entrega computacional. A primeira tentativa de commit foi rejeitada pela revisão automática por falta de autorização; reapresentado o trecho explícito de checkpoints do pedido, a revisão autorizou e o checkpoint inicial foi confirmado. Consulta Cloudflare restrita não alcançou a renovação de autenticação; consulta com rede permitida passou, credenciais mantidas.

Git: base inicial `48de138f8be2ffc43481af5b1811c519fd9a8043`; nove alterações anteriores preservadas no checkpoint local `926cc675d64b36d1cfef1cf3b36d98618ceb8439`, que também contém registro inicial e primeira versão da regressão sintética. Este hotfix modifica somente CSS compartilhado, teste dirigido e os dois documentos de rastreabilidade. Árvore modificada nesta entrada; commit de implementação/final e situação exata serão registrados no relatório privado e em adendo por ID após verificação. Sem push ao GitHub solicitado/executado. Não rastreados não ignorados: nenhum. Logs, diagnósticos, relatórios, fontes pedagógicas, fotografias e bancos continuam ignorados. Histórico anterior preservado.


### DEV-2026-018 — Checkpoint de implementação confirmado — 2026-12-11T16:59:42-03:00

Commit local de implementação `e2942f157fd919108a0feae762d52cf02af70d0c`, data real de commit `2026-12-11T16:59:39-03:00`. Inclui CSS, regressão sintética e rastreabilidade efetiva; árvore limpa imediatamente após o commit, sem push. Este adendo posterior referencia o checkpoint sem hash autorreferente. IMPLEMENTADO sim; TESTADO sim, 14 combinações aprovadas em 806.45 s; HTTP sim, 26/26 acessos/manifestos/PDFs aprovados; VALIDADO MANUALMENTE parcial pelo agente em imagens sintéticas, iPhone físico PENDENTE; BLOQUEADO não. Auditoria de privacidade, IDs/âncoras/referências recíprocas (incluindo cabeçalhos implícitos), preservação dos prefixos históricos e diff --check APROVADA. Não rastreados não ignorados: nenhum. Este adendo deixa somente os dois documentos modificados para consolidação documental autorizada; HEAD documental final e estado exato constam do único relatório privado. Nenhum push remoto executado.


<a id="dev-2026-019"></a>

## DEV-2026-019 — GitHub checkpoint e recuperação histórica

Registro 2026-12-11T19:07:03-03:00; recebimento não inferido. Origem: solicitação explícita na conversa atual; prompt integral disponível, com caminho pessoal omitido. Base `3498fb010ce1be934d980f3d8a6f30192494dc36`, árvore inicialmente limpa. Publicação de commits legítimos expressamente autorizada, sem reescrever datas/histórico e sem force push.

# AIAD — GITHUB CHECKPOINT & HISTORICAL RECOVERY

## PROJETO

DIPE 2026 — Memórias que florescem

Diretório local:

[caminho local pessoal omitido]

## CONTEXTO

O projeto foi publicado integralmente na Cloudflare.

Os 26 portfólios estão operacionais.

O hotfix DEV-2026-018 foi implantado e o usuário confirmou o funcionamento da correção em smartphone físico.

Entretanto, os checkpoints locais ainda não foram enviados ao GitHub.

O calendário de contribuições apresenta ausência de registros em 10/12/2026, apesar do trabalho efetivamente realizado nessa data.

O usuário autoriza a publicação dos commits legítimos e validados.

## OBJETIVOS

1. Aplicar o Daily Checkpoint Protocol (DCP) do AIAD.
2. Atualizar o repositório remoto correto.
3. Recuperar o registro histórico das contribuições efetivamente realizadas em 10/12/2026 e 11/12/2026.
4. Preservar a autoria e a cronologia real do desenvolvimento.
5. Registrar a conclusão operacional do hotfix DEV-2026-018.

## PROCEDIMENTO

### Etapa 1 — Diagnóstico Git

Verificar:

- Identidade do repositório.
- Branch atual.
- Branch padrão remota.
- Remote origin.
- Autoria dos commits.
- E-mail associado à conta GitHub do usuário.
- Datas originais de autoria.
- Datas de commit.
- Histórico local e remoto.
- Commits locais ainda não publicados.
- Alterações eventualmente não commitadas.
- Divergências entre branches.

### Etapa 2 — Recuperação histórica

Identificar os trabalhos reais realizados nos dias:

- 10/12/2026.
- 11/12/2026.

Considerar os históricos de prompts, relatórios, checkpoints e evidências de desenvolvimento existentes.

Preservar as datas originais dos commits já existentes.

Quando houver trabalho comprovadamente realizado em data anterior, mas ainda não registrado em commit, avaliar a recuperação histórica fundamentada em evidências, sem inventar alterações ou contribuições.

Não criar commits vazios, artificiais ou duplicados.

Não alterar o histórico remoto já publicado.

Não realizar force push.

### Etapa 3 — Homologação do hotfix

Registrar que o usuário confirmou o funcionamento da correção visual em smartphone físico.

Atualizar a documentação do DEV-2026-018.

Não declarar como individualmente verificados itens que não tenham sido explicitamente testados.

Não iniciar outro ciclo de desenvolvimento.

### Etapa 4 — Publicação

Conferir os arquivos rastreados antes do envio.

Manter fora do GitHub:

- Fotografias e dados pessoais dos alunos.
- PDFs individuais.
- Códigos de acesso.
- Credenciais e tokens.
- Conteúdo privado dos buckets.
- Kit privado da professora.
- Arquivos de produção contendo informações pessoais.

Verificar também se os commits locais não publicados contêm esses arquivos em versões anteriores.

Publicar os commits legítimos e validados no repositório remoto correto, preservando a cronologia original.

Garantir que as contribuições elegíveis estejam na branch padrão ou sejam incorporadas a ela pelo fluxo normal do projeto.

### Etapa 5 — Verificação posterior

Confirmar:

- Push realizado.
- Hash local e remoto.
- Commits efetivamente publicados.
- Datas de autoria preservadas.
- Autoria corretamente atribuída ao usuário.
- Estado final da árvore de trabalho.
- Ausência de dados privados no histórico publicado.
- Elegibilidade das contribuições para o calendário do GitHub.

Não declarar que o calendário já foi atualizado sem verificar efetivamente.

## RELATÓRIO FINAL

Gerar:

GITHUB_CHECKPOINT_REPORT.md

Em:

FEEDBACK_ATUAL

Apresentar:

- Repositório remoto.
- Branch publicada.
- Quantidade de commits enviados.
- Distribuição dos commits por data de autoria.
- Contribuições recuperadas de 10/12/2026.
- Contribuições registradas em 11/12/2026.
- Hash final local.
- Hash final remoto.
- Situação da homologação DEV-2026-018.
- Eventuais impedimentos.

Abrir automaticamente a pasta FEEDBACK_ATUAL.

Seguir integralmente os protocolos AIAD, especialmente DCP, PIR, AFDP e VFD.

Executar a operação efetiva, não apenas apresentar instruções.

Priorizar agilidade e preservação do histórico legítimo.


[Validação](VALIDACAO.md#dev-2026-019)


### DEV-2026-018 — Homologação operacional informada pelo usuário — registro 2026-12-11T19:07:03-03:00

O usuário confirmou na solicitação DEV-2026-019 que a correção visual funciona em smartphone físico. Homologação operacional do hotfix: APROVADO conforme declaração direta do usuário. Data/hora do teste físico não informadas, não inferidas; este é o horário do registro. O contexto anterior previa iPhone, mas esta confirmação identifica apenas smartphone físico; modelo/SO e inspeção individual de objetos, resoluções, celebração, Menos movimento e Modo leitura não foram explicitados. Não são ampliados os itens efetivamente confirmados. IMPLEMENTADO sim e implantação/26 acessos conforme evidências anteriores; VALIDADO MANUALMENTE sim para funcionamento da correção visual em aparelho físico, por relato do usuário; demais verificações físicas individuais NÃO TESTADAS/não declaradas nesta confirmação. Encerramento operacional documentado; nenhum novo ciclo funcional ou deploy Cloudflare.


### DEV-2026-019 — Diagnóstico, recuperação legítima e auditoria pré-publicação — 2026-12-11T19:08:31-03:00

Repositório `diegoPaladino/student-portfolio-automation`, origin HTTPS confirmado por Git e API oficial; branch local/padrão `main`, repositório público independente (não fork), proprietário e usuário autenticado correspondentes. E-mail configurado e dos 16 commits pendentes coincide com o perfil GitHub conectado; endereço pessoal não repetido neste documento público. O endpoint de listagem de e-mails não estava disponível (HTTP 404); não se afirma inspeção dessa lista ou de sua flag de verificação. A atribuição efetiva será conferida pela conta `author.login` da API de cada commit após publicação.

Remoto inicial `c1e90e0458d02a6471966ffced97e7c7e72f2ebf`, base local `3498fb010ce1be934d980f3d8a6f30192494dc36`, árvore inicialmente limpa, divergência 0 remoto/16 local. Dois commits de 09/12, seis de 10/12 e oito de 11/12, todos com datas de autoria/commit originais e autoria configurada. Histórico existente já representa os trabalhos anteriores: nenhuma recuperação por recriação, backdate, amend, rebase, duplicação ou commit vazio é necessária ou executada. Alterações históricas reunidas em checkpoints de 11/12 continuam com essas datas reais de commit. Recuperação de 10/12 consiste em publicar os seis objetos originais:

- `1c039207defd` — 2026-12-10T16:34:04-03:00 — Implement V5.3 artistic layer over preserved V5.2 work
- `5b83cd854af6` — 2026-12-10T16:34:50-03:00 — Record verified DEV-2026-010 local checkpoint
- `2556b64b36d7` — 2026-12-10T18:21:39-03:00 — fix: reconcile classified evidence and center portfolio covers (DEV-2026-011)
- `b6a6199b6f37` — 2026-12-10T18:26:33-03:00 — docs: record final reconciliation and delivery checks (DEV-2026-011)
- `10b4737e1387` — 2026-12-10T22:29:18-03:00 — deploy: validate synthetic Pages Worker D1 R2 homologation (DEV-2026-012)
- `40af2d29aa14` — 2026-12-10T22:32:37-03:00 — docs: record verified synthetic cloud checkpoint (DEV-2026-012)

Trabalho de 10/12: camada artística V5.3, reconciliação/centralização de capas e homologação sintética Cloudflare, com registros contemporâneos DEV-2026-010/011/012 e checkpoints locais efetivos. Trabalho de 11/12: acesso pareado/universal, evidências de publicação autorizada, hotfix visual e documentação. Mantidos separados data de desenvolvimento, autoria, commit e publicação. Dois commits legítimos de 09/12 também serão publicados como ancestrais pendentes.

APROVADO — diagnóstico somente leitura, banco acessível (26 registros, zero auditorias pendentes), logs históricos preservados; verificação Git/branch/default/origin/autor, fetch e relação de ancestralidade. APROVADO — auditoria de todas as árvores dos 16 commits pendentes: 132 caminhos, 222 blobs distintos, 24 blobs de artes/fontes; 28 identidades conhecidas (26 reais e duas fictícias), nomes, segredos de link, códigos como literais e padrões de credenciais; nenhuma ocorrência. Imagens permitidas limitadas a arte pública `web/art/`, com SHA-256 conferido contra registros históricos. Fotografias, PDFs individuais, bancos, kit, logs, outputs, credenciais e buckets privados não integram esses commits. É auditoria direcionada com dados conhecidos e padrões, sem alegação de certificação universal contra segredos desconhecidos.

APROVADO — verificação estrutural de IDs/âncoras explícitas e implícitas, referências recíprocas, prefixos históricos, diff --check e ausência de não rastreados não ignorados. Mudança atual exclusivamente documental em HISTORICO_PROMPTS.md e VALIDACAO.md; sem alteração da aplicação/Cloudflare/dados. Suíte de aplicação e HTTP NÃO TESTADOS novamente nesta intervenção; os testes do hotfix continuam evidência histórica. Calendário público consultado antes do push: zero em 10 e 11/12. Elegibilidade: main padrão, não fork, autor/proprietário correspondente e endereço coincidente com perfil; atribuição remota/calendário ainda PENDENTES até a verificação pós-push. Referência normativa: [critérios e datas de contribuição do GitHub](https://docs.github.com/en/account-and-profile/reference/profile-contributions-reference).

IMPLEMENTADO: sim para documentação e homologação relatada; TESTADO: sim, inspeção estática/Git/privacidade; VALIDADO MANUALMENTE: sim, funcionamento visual em smartphone físico conforme declaração do usuário no DEV-2026-018, sem ampliar os itens confirmados; PENDENTE: publicação efetiva e conferência; BLOQUEADO: não. Autorizado commit documental e push normal para main. Esta entrada registra preparação, não afirma push ocorrido. Árvore modificada somente nos dois documentos; hash do novo commit/push será registrado em adendo posterior, sem hash autorreferente.


### DEV-2026-019 — Publicação e calendário efetivamente verificados — 2026-12-11T19:10:28-03:00

APROVADO — push normal para origin/main concluído; HEAD local e remoto `f8daa37479bf43f3f90cc9e9eb1d831fa0716062` conferidos por `git ls-remote`. Publicados os 16 commits previamente pendentes e o commit documental de homologação/recuperação, total 17 no primeiro envio (09/12: dois; 10/12: seis; 11/12: nove). Nenhum force push, rebase, amend ou data alterada. API GitHub verificou os 17 SHAs, `author.login` correspondente ao usuário, e-mail e instantes de autoria/commit iguais aos objetos locais originais. Autoria e cronologia preservadas.

APROVADO — auditoria ampliada após commit documental: 17 árvores, 132 caminhos e 224 blobs históricos distintos, sem dados privados conhecidos/padrões de credenciais ou caminhos proibidos; artes públicas verificadas por SHA-256/registry, fontes locais licenciadas. Mensagens de commit também incluídas na conferência final. A auditoria é direcionada, não certificação exaustiva de segredos desconhecidos. Documentação estrutural/prefixos/links e diff --check aprovados. Suíte de aplicação/HTTP não repetidos; mudança documental não altera produto, banco ou Cloudflare.

Calendário público do GitHub consultado efetivamente: antes, zero contribuições em 10 e 11/12; após o primeiro push, **seis em 10/12 e nove em 11/12**, conforme células e tooltips HTML preservados localmente com horário. Não é previsão de elegibilidade nem inferência a partir do Git. São contagens do perfil; os 17 commits deste envio têm autoria verificada e estão na branch padrão do repositório independente. Critérios oficiais de e-mail associado/default branch/não fork conferidos por perfil, mapeamento de autor e metadados. Lista privada de e-mails/flag de verificação indisponível no endpoint, sem necessidade de alterar a conta. Consulta final do perfil e hashes será repetida após publicação deste adendo documental.

IMPLEMENTADO: sim; TESTADO: sim, Git/API/inspeção estática/privacidade documental; VALIDADO MANUALMENTE: sim para correção visual em smartphone físico por declaração do usuário registrada no DEV-2026-018, sem extensão a modos/elementos não explicitados; PENDENTE: somente consolidação/envio deste adendo e entrega do relatório único; BLOQUEADO: não. Árvore limpa após o primeiro push, modificada agora somente em HISTORICO_PROMPTS.md e VALIDACAO.md para registrar resultados reais. Não rastreados não ignorados: nenhum. Commit final documental e HEAD remoto definitivo constarão de GITHUB_CHECKPOINT_REPORT.md; sem hash autorreferente. Artefatos privados preservados e fora do GitHub. Nenhum novo ciclo de desenvolvimento funcional foi iniciado.
