# Validação do MVP 1

Execução local em Python 3.11.3: `python -m pytest -q` — **8 testes aprovados**, última execução em 7,44 segundos.

Cobertura exercitada com dados sintéticos: lista de alunos repetida e edição, matrícula única, catálogo idempotente de 12 seções/27 campos/25 obrigatórios, preservação binária e hash de imagens, rejeição de conteúdo inválido, proteção de caminhos, associações únicas, estados não aprovados sem progresso, aprovação e reabertura do banco, conclusão total incluindo síntese opcional, rejeição e desvinculação, pastas com arquivo inválido/duplicado e Excel vazio/preenchido com cinco abas.

Streamlit AppTest abriu as seis telas com aluno e fotografia sintéticos, selecionou Aprovada na revisão, salvou pela interface e confirmou incremento da completude no banco. Não substitui avaliação de usabilidade pela professora nem valida correspondência pedagógica de fotos reais.

Inicialização real local concluída: 26 alunos importados da lista original; 27 campos de evidência; nenhuma fotografia real importada ou enviada. Documentos de referência preservados. Relatórios não contêm matrículas. Não foram implementados PDF, geração em lote ou publicação.


---

## Validação incremental — logs, diagnóstico e continuidade

- Data/hora do registro: 2026-11-17T16:24:22-03:00 (America/Sao_Paulo).
- Base Git: `97fd03c2eeccc20faba426d8435af78382791975`; árvore local modificada, melhorias ainda sem commit. Esse hash identifica a base, não um commit das melhorias.
- Ambiente: Windows 10; Python 3.11.3; bibliotecas instaladas no ambiente local, sem dependências novas.
- **APROVADO — suíte automatizada**: `python -m src.validate`; última execução concluída em 2026-11-17T19:23:10.070893+00:00; **22 aprovados, 0 reprovados, 0 ignorados, 0 erros**, exit code 0; pytest informou 12,44 segundos. Comandos anteriores de regressão: `python -m pytest -q` (8 e depois 18 aprovados); execuções intermediárias do validador (20 e 21 aprovados). Cada execução do validador preserva JUnit e resumo em outputs, sem substituir artefatos históricos.
- **APROVADO — funcionalidades existentes**: cadastro/importação idempotente, catálogo preservado, imagens sintéticas, associação, persistência de aprovação, completude e cinco abas Excel; navegação pelas seis telas e aprovação via Streamlit AppTest.
- **APROVADO — observabilidade**: configuração idempotente, handlers sem duplicação, rotação e retenção de três arquivos, stack sanitizado, mensagens externas e nomes/caminhos sintéticos omitidos, auditoria estruturada persistente e correlacionada, rollback sem sucesso falso, recuperação de falha de disco simulada, associação a aluno inexistente recusada e registrada, falha de banco e exportação registradas, OFF e configuração inválida, startup único e shutdown normal em subprocesso.
- **APROVADO — interface sob falha**: AppTest simulou ValueError, erro SQLite e RuntimeError; mensagens técnicas sintéticas não apareceram na interface. A tela de relatórios só gera bytes mediante ação explícita e não repete auditoria ao reexecutar.
- **APROVADO — migração**: teste automatizado de banco legado e verificação local conservaram cadastros. Antes de inicializar as tabelas adicionais, foi criado backup SQLite privado em outputs/baseline-before-observability.sqlite3. Banco local continuou com 26 alunos e 27 requisitos; nenhuma foto real usada nos testes.
- **APROVADO — inicialização real do servidor**: processo Streamlit local iniciado com `python -m streamlit run app.py --server.address 127.0.0.1 --server.port 8501 --server.headless true --browser.gatherUsageStats false`; consulta a `http://127.0.0.1:8501/_stcore/health` retornou HTTP 200 e `ok`. O processo criado exclusivamente para essa verificação foi encerrado depois. Esse teste HTTP verifica o servidor; a execução das telas foi verificada separadamente por AppTest.
- **APROVADO — diagnóstico**: `python -m src.diagnostics` gerou outputs/diagnostico.json, com acesso somente leitura, contagens esperadas, zero auditorias pendentes, resumo de testes disponível e nenhuma configuração inválida. Testes também cobriram banco ausente sem criação e remoção de texto externo no resumo de erros.
- **APROVADO — higiene Git**: `git diff --check` sem erros de whitespace; `git check-ignore` confirmou exclusão de logs/app.log, logs/errors.log, logs/audit.jsonl, outputs/diagnostico.json e data/portfolio.sqlite3.

### Problemas encontrados e correções aplicadas

1. O histórico SQLite anterior não tinha logs persistentes nem diagnóstico. Acrescentados logging centralizado, outbox transacional, exportação JSONL, comandos de diagnóstico e validação.
2. A interface anterior podia exibir o texto bruto de ValueError e não tratava erros SQLite gerais. Mensagens agora são seguras, com detalhes técnicos sanitizados nos logs; exceções de serviço são relançadas, preservando rollback.
3. A exportação era executada em toda reexecução da tela. Agora é explícita, com download dos bytes preparados e evento somente após geração bem-sucedida.
4. Desvincular não significa que uma substituição foi concluída. Eventos separados e marcador transacional distinguem desvinculação e associação posterior ao mesmo campo, mantendo histórico anterior.
5. Durante a implementação, foram detectados caracteres acentuados corrompidos pela passagem de scripts via shell e reconfiguração de logging no callback de saída de testes. Corrigidos UTF-8 e callback de shutdown vinculado ao logger já configurado; suíte final passou após as correções. Registros de teste anteriores foram preservados localmente.

### Pendências e próximas verificações

- **NÃO TESTADO**: revisão visual manual em navegador e avaliação de usabilidade pela professora; não confundir AppTest com essa revisão.
- **NÃO TESTADO**: interrupção real durante commit/escrita, disco fisicamente cheio e execução concorrente de vários processos. Foram testados rollback e falha simulada de escrita; a entrega JSONL continua pelo menos uma vez e pode repetir event_id após interrupção.
- **NÃO TESTADO**: fluxo pedagógico com fotografias reais, intencionalmente fora da suíte sintética; conferir localmente sem publicar dados.
- Limitações conhecidas: auditoria anterior à migração permanece apenas no histórico SQLite; não há reconstrução retroativa do JSONL. Rotação não limpa histórico/outbox do banco. OFF desativa logs técnicos, preservando auditoria. Shutdown abrupto pode não gerar evento. Uso suportado é um processo local.
- Próximas verificações: revisão da professora, simulação controlada de recuperação de backup e observação dos primeiros eventos reais de importação/revisão; nenhuma dessas verificações foi marcada como concluída.
- Nenhum teste final **REPROVADO** ou **BLOQUEADO**. MVPs 2, 3 e 4 não implementados; catálogo pedagógico sem alterações.


---

## MVP 2 — etapa 1: editor visual de templates

- Registro: 2026-11-17T21:43:27-03:00 (fuso local America/Sao_Paulo). Base Git `426db950e0ed6dff4ece018b1a7d11a71616dfce`; árvore local modificada, sem commit desta etapa.
- Ambiente: Windows 10, Python 3.11.3, Streamlit 1.53.0, Pillow. Playwright/Chromium disponíveis para teste; nenhuma dependência nova na execução do aplicativo.
- **APROVADO — suíte completa**: `python -m src.validate`; conclusão 2026-11-18T00:42:40.537704+00:00; **39 aprovados, 0 reprovados, 0 ignorados, 0 erros**, exit code 0; pytest informou 44,89 s. Artefatos JUnit e resumos por execução preservados em outputs.
- **APROVADO — regressões do MVP 1**: testes anteriores mantidos, incluindo cadastro, fotos sintéticas, revisão, completude, Excel, observabilidade e navegação. AppTest agora abre também Editor de Templates. `git diff --exit-code -- src/core.py config/catalog.json src/settings.py` confirmou esses arquivos inalterados.
- **APROVADO — modelo/persistência**: JSON com leitura/serialização, versões, campos desconhecidos preservados, revisão desatualizada recusada, coordenadas normalizadas e limites/NaN, requisitos reais do catálogo com alias P04_F01/04-1 e rejeição de associação a projeto incorreto, fundo original preservado por hash, proteção de caminhos, leitura de JSON corrompido com erro registrado.
- **APROVADO — composição**: fundos verticais 400x1200, horizontais 1000x300 e quadrados 600x600; fotos horizontais, verticais e quadradas em contain/cover; originais inalterados; quatro tipos de texto; aviso de overflow; marcador sintético sem inserir evidência. Prévia de aluno sintético com foto Recebida/Aprovada/Rejeitada confirmou uso exclusivo das aprovadas e indicação de ausência nos outros estados.
- **APROVADO — gravação sob falha**: os.replace foi simulado com erro; template anterior permaneceu legível, snapshot completo foi preservado e nova tentativa salvou revisão seguinte sem sobrescrever versões. Lock serializa saves entre threads do mesmo processo; múltiplos processos continuam fora do uso suportado.
- **APROVADO — navegador real, dados sintéticos**: Chromium iniciou servidor Streamlit em porta local livre, verificou health HTTP, abriu Editor de Templates, importou PNG branco 400x1200, desenhou retângulo com mouse, moveu, redimensionou pela alça, ajustou X numericamente, selecionou cover, mudou zoom e voltou sem distorção, alterou nome, salvou versão 1, verificou JSON, reabriu e excluiu outra região. Captura sintética em outputs/editor-template-sintetico.png; também inspecionada visualmente nesta sessão. Não é teste com arte-matriz real nem foto de criança.
- **APROVADO — diagnóstico do ambiente real**: `python -m src.diagnostics` confirmou 26 alunos, 27 requisitos, zero auditorias pendentes e nenhum problema de configuração. Não houve migração de esquema SQLite nesta etapa.
- **APROVADO — privacidade/versionamento**: git check-ignore confirmou assets/backgrounds, data/templates e a captura em outputs fora do Git. Nenhum original pedagógico foi modificado. Não foram gerados PDFs, artes Low Poly ou fotografias demonstrativas realistas.

### Problemas encontrados e corrigidos

1. Após o primeiro save, a lista de arquivos só aparecia no próximo rerun. O save agora atualiza a sessão e refaz a tela, preservando aviso e prévia.
2. O primeiro teste de upload apontava ao dropzone em vez do input file. Corrigido o seletor do teste.
3. Uma execução intermediária teve 38 aprovados e uma falha de timing: o teste contava a alça de seleção enquanto a reabertura ainda estava em andamento. Corrigida a espera pelo estado renderizado; execução final com 39 aprovados, sem ignorados.
4. Revisão da persistência identificou risco de snapshot parcial e bloqueio de revisão após falha de publicação. Snapshot passou a ser publicado por hard link do temporário completo; tentativas futuras usam números ainda livres. O teste de falha confirma preservação e recuperação.

### Pendências e limites

- **NÃO TESTADO**: artes Low Poly 3D externas reais, fotografia de criança real, avaliação de usabilidade pela professora, dispositivos de toque, navegadores além do Chromium, empacotamento Windows sem Python, disco cheio/interrupção física e armazenamento FAT/rede.
- **NÃO TESTADO**: recuperação de histórico via procedimento manual. Revisões são preservadas, mas a interface só abre a versão atual.
- Não há restauração de rascunho após fechar navegador, editor avançado de fonte, ajuste de recorte arrastando a foto, PDF definitivo, lote, portal, transição automática ou composição contínua entre módulos. Foco fotográfico é ajustado por porcentagens; ordem/sobreposição/transição ficam preparados no JSON. Textos longos são cortados com aviso.
- Próxima verificação recomendada: importar uma arte-matriz real fornecida pela professora e conferir legibilidade, enquadramento e campos antes de planejar PDF. Não ampliar escopo automaticamente.
- Estado final desta etapa: testes executados **APROVADOS**; nenhuma falha final **REPROVADA** ou **BLOQUEADA**. As verificações acima marcadas como NÃO TESTADO permanecem pendentes.


---

## Inicializador Windows - verificacoes locais

- Registro: 2026-11-19T20:48:32-03:00 (America/Sao_Paulo). Base Git `426db950e0ed6dff4ece018b1a7d11a71616dfce`; arvore modificada antes e depois desta tarefa, sem commit do inicializador. Resultados abaixo sao verificacoes locais, nao uma entrega commitada. Alteracoes anteriores preservadas.
- Causa observada: `.venv/Scripts/python.exe` nao existia. Nenhum ambiente virtual identificado na raiz; Python 3.11.3 e Streamlit 1.53.0 estavam instalados no Python do usuario. Entrada confirmada: app.py. Criada .venv por venv --system-site-packages, aproveitando bibliotecas existentes, sem reinstalacao cotidiana.
- **APROVADO - preparacao por PowerShell**: scripts/ambiente.ps1 instalar criou ambiente; repeticao verificou requisitos compativeis sem executar pip. Check de runtime exclui pytest, ferramenta de desenvolvimento.
- **APROVADO - testes automatizados**: .venv/Scripts/python.exe -m src.validate; 42 aprovados, zero falhas/erros/ignorados; 55,87 s, exit 0; resumo persistente em outputs, conclusao 2026-11-19T23:47:26.209322+00:00. Inclui dashboard/AppTest, Editor de Templates, teste Chromium sintetico existente e tres testes novos do inicializador.
- **APROVADO - HTTP em teste automatizado Windows**: servidor real respondeu HTTP 200/ok; socket sintetico ocupou 8501 e servidor escolheu outra porta; segunda chamada reutilizou instancia; CTRL_BREAK encerrou processo filho, removeu estado da porta e deixou o socket de outro aplicativo intacto. Dados e logs do teste foram temporarios/sinteticos.
- **APROVADO - teste unitario de navegador**: mock confirmou uma abertura somente depois de health falhar e depois responder. Nao equivale a revisao manual do navegador padrao.
- **APROVADO - diagnostico somente leitura**: banco acessivel, sem pendencias de auditoria ou problemas de configuracao. Dados reais nao foram usados nos testes.
- **APROVADO - higiene**: git diff --check sem erros; git check-ignore confirmou ambiente, lock, logs e banco excluidos; lista de arquivos rastreados inspecionada, sem fotografias, bancos, logs ou documentos pessoais. Nenhum commit criado.
- **REPROVADO - compatibilidade global de pacotes**: pip check encontrou conflitos preexistentes em pacotes de outros aplicativos (incluindo Pillow, numpy e cachetools); nao foram alterados para evitar afetar outros softwares. Requisitos de execucao deste aplicativo conferidos pelo launcher e suite passaram. Ambiente criado compartilha pacotes do Python de origem e nao e distribuicao isolada.
- **BLOQUEADO - atualizacao de ferramenta de desenvolvimento**: pytest instalado 7.3.1, abaixo de >=8,<10 em requirements.txt. Tentativa inicial de pip nao conseguiu acessar a rede. Suite executada com versao existente, explicitamente fora da faixa declarada. Uso cotidiano nao depende de pytest.
- Corrigido durante desenvolvimento: leitor de requirements passou a aceitar BOM UTF-8. Primeira rodada teve 2 falhas e 1 aprovado; apos correcao, 3/3 novos testes e suite completa 42/42 passaram. Logs sanitizados dessa tentativa preservados localmente.
- **NAO TESTADO**: duplo clique no Windows Explorer, revisao manual do navegador padrao, maquina Windows limpa, ausencia total de Python, perda fisica de energia e encerramento forcado da janela. Fechar a aba nao encerra servidor; usar Ctrl+C na janela original. Servidores iniciados manualmente nao sao identificados pelo lock: devem ser encerrados antes da adocao do inicializador.
- Nenhuma alteracao pedagogica, de layout, de esquema do banco ou de servicos do editor nesta tarefa.

- **APROVADO - arquivo de preparo BAT**: cmd.exe /c INSTALAR_AMBIENTE.bat retornou 0 e confirmou requisitos compativeis duas vezes; nao acionou pip. Esta verificacao por terminal nao valida duplo clique no Explorer.

---

## MVP 2 — editor semântico e textos pedagógicos

- Registro: 2026-11-19T21:46:02-03:00 (America/Sao_Paulo). Base Git `426db950e0ed6dff4ece018b1a7d11a71616dfce`. Árvore já modificada antes desta tarefa e continua modificada, com arquivos novos; sem commit desta melhoria. Alterações anteriores preservadas. Os resultados abaixo são verificações locais, não uma entrega commitada.
- **APROVADO — suíte automatizada final**: `.venv/Scripts/python.exe -m src.validate`; 48 aprovados, 0 reprovados, 0 erros, 1 ignorado, exit code 0, 72,40 s. Conclusão em 2026-11-20T00:45:41.111763+00:00. Resumo e JUnit por execução preservados em outputs. Python 3.11.3, Streamlit 1.53.0; pytest 7.3.1 compartilhado permanece abaixo da faixa declarada, conforme limitação já registrada. Nenhuma instalação adicional nesta tarefa.
- **NÃO TESTADO nesta execução — teste ignorado**: teste Windows do inicializador que precisa reservar 8501; a porta já estava ocupada. Nenhum processo existente foi encerrado. Os outros testes do inicializador passaram; a validação anterior de porta/reutilização continua registrada acima.
- **APROVADO — catálogo, testes sintéticos**: importação de 13 seções, redação e pontuação preservadas, parágrafos, sublinhados vinculados ao nome, linhas de origem, campos ausentes, exclusão de comentário editorial dos textos de composição, descrições fotográficas distintas de legendas, reimportação sem substituir edições e snapshots locais por hash.
- **APROVADO — persistência e precedência, testes sintéticos**: original/global/individual, atualização global preservando individual, remoção/restauração com histórico preservado, revisão otimista, reabertura SQLite, recusa de campo não textual e aluno inexistente, rollback da edição e da auditoria quando a transação falha. Auditoria usa outbox após commit do banco e não inclui conteúdo textual.
- **APROVADO — templates e composição, testes sintéticos**: sete tipos, campos validados contra a seção, associação aos requisitos existentes, serialização/reabertura, aceitação do esquema 1 e publicação aditiva no esquema 2, fontes instaladas com caracteres portugueses, configurações inválidas recusadas, transbordamento vertical e horizontal, composição alterada pela personalização e ausência de evidências artificiais. Regressões do MVP 1 e do Editor de Templates anterior passaram.
- **APROVADO — HTTP e navegador automatizado Chromium**: o teste anterior de mouse continuou passando. Novo fluxo selecionou Projeto 4, importou fundo branco sintético 400x1200, criou título, abertura, duas fotos com 04-1/04-2 e duas legendas; verificou carregamento automático do texto sintético, preservação do vínculo ao trocar tipo, tamanho 48, cor e alinhamento, salvou seis regiões, editou título global pela interface e confirmou o texto no SQLite. Encerrou somente o servidor do teste, iniciou outro processo e reabriu o template com os mesmos vínculos/estilos e a edição global. Captura local em outputs/editor-semantico-sintetico.png, também inspecionada visualmente nesta sessão. Não é revisão manual interativa pela professora.
- **APROVADO — conferência local da referência real, separada da suíte**: catálogo privado gerado em config/conteudo_pedagogico_2026.json com 91 campos em 13 seções; conferida a correspondência de cada texto com suas linhas no TXT. Campos ausentes permaneceram ausentes. A arte da horta, de 887x1774, foi composta com título, subtítulo, abertura e legendas originais, usando apenas placeholders fotográficos, sem aluno real. PNG local em outputs/editor-p04-revisao-local.png foi inspecionado visualmente. Hashes do TXT e da arte antes/depois permaneceram iguais. O rascunho de conferência usa armazenamento separado em outputs, não altera templates da usuária e não é portfólio definitivo.
- **APROVADO — diagnóstico de leitura do banco local**: acesso aprovado, contagens anteriores preservadas, zero auditorias pendentes e nenhum problema de configuração. A tabela de revisões é aditiva; cadastro, catálogo de requisitos, evidências e serviços do MVP 1 não foram reestruturados.
- **APROVADO — higiene**: git diff --check sem erros; lista rastreada inspecionada. Catálogo pedagógico local, snapshots, TXT original, arte, capturas, banco e logs permanecem fora do Git. O catálogo contém textos privados e não foi adicionado à lista permitida de configuração pública. Código e documentação de uso não copiam assinaturas, nomes de alunos nem caminhos pessoais nos logs.

### Ajustes e falhas intermediárias observadas

- Rodada dirigida de modelo/interface: 25 testes aprovados. A primeira rodada de navegador teve um teste aprovado e uma falha no seletor do combobox Streamlit; o seletor foi corrigido. Execuções seguintes revelaram reexecução/recolhimento do painel e sincronização da edição textual. O painel passou a abrir expandido e o texto editável passou a usar formulário com envio explícito, preservando o conteúdo até salvar. O teste passou a aguardar o formulário completo antes de interagir.
- Uma execução intermediária do validador teve 47 aprovados, 1 reprovado e 1 ignorado enquanto esses ajustes eram concluídos. A execução final acima substitui o resultado corrente sem remover os artefatos históricos. O teste dirigido de reinício/reabertura também passou separadamente em 34,50 s.
- Medidas de caracteres e fontes foram armazenadas em cache para evitar repetir consultas tipográficas na quebra de textos longos. As métricas usadas para quebra e desenho permanecem as mesmas.

### Limitações e pendências

- **NÃO TESTADO**: avaliação interativa pela professora, legibilidade em smartphone físico, fotos reais, navegadores além de Chromium, toque, interrupção física, disco cheio e migração em outra máquina. A inspeção estática de PNG e a automação Chromium não equivalem a essas revisões.
- Sem ampliação automática da altura da arte, redução automática de fonte, rich text, fontes enviadas pelo usuário, PDF, lote ou portal. Transbordamento recebe borda e aviso; o texto completo permanece salvo. A professora pode aumentar a região dentro da arte ou ajustar a fonte.
- Seminegrito em Arial/Georgia utiliza a variante negrito disponível; Segoe UI utiliza a variante própria. As fontes são lidas do sistema, sem redistribuição. O parser espera a estrutura atual do TXT; mudanças de formato exigem revisão. Catálogo e originais privados precisam acompanhar o backup local.
- Rascunhos de regiões precisam do botão Salvar template; edições de texto precisam do botão Salvar edição de texto. A prévia deve ser atualizada após mudar textos. Encerrar o navegador sem salvar pode perder rascunhos.
- Uso e restauração documentados em docs/EDITOR_SEMANTICO.md. Nenhuma funcionalidade de MVP futuro foi antecipada.

---

## Preparacao para versionamento no GitHub

- Registro: 2026-11-20T15:23:00-03:00 (America/Sao_Paulo). Base Git `426db950e0ed6dff4ece018b1a7d11a71616dfce`; arvore modificada com as entregas locais do inicializador e editor, antes do commit. Historico anterior preservado.
- **APROVADO - testes automatizados**: `.venv/Scripts/python.exe -m src.validate`; 48 aprovados, 1 ignorado, nenhuma falha, em 113,59 s. Resumo persistente e JUnit permanecem locais em outputs. Permanece a limitacao anterior da versao instalada de pytest.
- **NAO TESTADO - caso ignorado**: teste do inicializador com reserva da porta 8501, ocupada no ambiente; nenhum servidor existente foi encerrado.
- **APROVADO - diagnostico somente leitura**: banco acessivel, zero auditorias pendentes e nenhum problema de configuracao. Erro historico do inicializador permanece nos logs; nao foi observado novo erro neste diagnostico.
- **APROVADO - higiene de publicacao**: arquivos rastreados e novos conferidos; apenas codigo, configuracao publica, testes e documentacao. Banco, logs, diagnostico, catalogo pedagogico privado, fotos, artes e documentos originais permanecem excluidos. `git diff --check` sem erros.
- **APROVADO - acesso remoto de leitura**: GitHub respondeu com a mesma base Git. Commit e envio serao verificados separadamente apos este registro.
- **NAO TESTADO - revisao manual em navegador**: nao realizada nesta tarefa; testes automatizados de navegador nao equivalem a revisao manual. Nenhuma verificacao HTTP manual separada foi realizada.

---

## Textos automaticos no rascunho do template

- Registro: 2026-11-20T16:08:12-03:00 (America/Sao_Paulo). Base Git `e90aeee3aca284398bb81a9361ab05c3e3469187`; arvore limpa ao iniciar e modificada durante esta tarefa, antes do commit. Historico preservado.
- Causa observada: template local do Projeto 4 tinha texto literal vazio e nenhuma regiao de legenda; as duas fotos apontavam ao mesmo requisito. A referencia original e o catalogo local contem os textos correspondentes. Nenhum conteudo privado foi copiado para esta documentacao.
- Implementado comando Preencher textos do projeto, trabalhando no rascunho atual; vincula texto vazio, acrescenta campos ausentes, mede altura das legendas e procura espaco livre. Preserva conteudo preenchido e fotos. Repeticao nao duplica vinculos. Requisitos fotograficos repetidos recebem aviso, sem alteracao automatica da associacao. Persistencia continua explicita em Salvar template.
- **APROVADO - diagnostico somente leitura**: banco acessivel, nenhuma auditoria pendente e nenhum problema de configuracao. Logs recentes consultados; erro historico de inicializacao permanece registrado, sem nova ocorrencia identificada nesta verificacao.
- **APROVADO - suite automatizada intermediaria**: `.venv/Scripts/python.exe -m src.validate`; 50 aprovados, 1 ignorado, nenhuma falha, em 92,59 s. O ajuste final de altura e busca horizontal foi posterior a essa rodada. Resumos anteriores preservados localmente.
- **APROVADO - testes dirigidos apos ajuste de layout**: `.venv/Scripts/python.exe -m pytest -q tests/test_pedagogy.py`; 8 aprovados, em 8,49 s. Cobertos preenchimento, preservacao de fotos e texto personalizado, falta de espaco, IDs fotograficos canonicos/aliases, duplicidade de requisito, repeticao, persistencia e composicao sintetica.
- **APROVADO - conferencia local separada da suite**: correspondencia entre referencia e catalogo dos campos de introducao e legendas do Projeto 4; hash do original preservado. Previa em memoria do template existente mostrou introducao e legenda vinculadas, com aviso de requisito repetido. Outra copia apenas em memoria recebeu requisitos distintos e mostrou introducao e duas legendas sem transbordamento; PNG inspecionado visualmente, sem salvar ou alterar o template original. Capturas e scripts de conferencia continuam privados em outputs.
- **NAO TESTADO - revisao manual interativa em navegador**: nao realizada. Inspecao estatica de PNG e automacao Chromium nao equivalem a essa revisao. Nenhuma verificacao HTTP manual separada foi realizada.
- **APROVADO - higiene Git**: arquivos rastreados conferidos; original, banco, logs e capturas continuam excluidos. Sem nova dependencia ou alteracao pedagogica. Permanece a limitacao da versao instalada de pytest documentada anteriormente.
- **APROVADO - suite automatizada final apos todos os ajustes**: `.venv/Scripts/python.exe -m src.validate`; 50 aprovados, 1 ignorado, zero falhas, exit 0, em 78,22 s. Resumo persistente atualizado em outputs. Inclui regressao Chromium do comando de preenchimento, preservacao do arquivo salvo e ausencia de duplicacao de regioes, alem dos testes existentes de mouse, reabertura e edicao.
- **NAO TESTADO - caso ignorado**: teste do inicializador que reserva 8501, ocupada no ambiente. Nenhum servidor existente foi encerrado. A verificacao HTTP automatizada esta integrada aos testes de navegador; nao foi feita revisao HTTP manual independente.

---

## Selecao de projeto e catalogo de textos no editor

- Registro: 2026-11-20T18:47:52-03:00 (America/Sao_Paulo). Base Git `745eb02e2fd68c7b6c225cf9928c47690e348138`. Arvore limpa ao iniciar e modificada nesta tarefa antes do commit. Historico anterior preservado.
- Problema identificado: a chamada individual estava disponivel como campo tecnico, mas a regiao de subtitulo da usuaria permanecia com texto livre. O fluxo exigia descobrir a origem e o codigo do campo. Acrescentados seletor de projeto no componente e catalogo agrupado, com nomes legiveis, previa textual e aplicacao direta a uma regiao de texto, preservando tipo, posicao e estilo.
- Troca de projeto explicita remapeia vinculos equivalentes no rascunho atual, incluindo fontes inativas e requisitos fotograficos. Campo inexistente no destino recusa a troca sem modificar o template salvo. Texto livre e geometria sao preservados. Persistencia continua pelo botao Salvar template.
- **APROVADO - diagnostico somente leitura**: banco acessivel, zero auditorias pendentes, nenhuma configuracao invalida. Logs tecnicos e auditoria recentes consultados; apenas erro historico ja registrado no log de erros. Nenhuma alteracao no cadastro ou na estrutura pedagogica.
- **APROVADO - verificacao local da referencia**: chamada individual do Projeto 4 coincide entre TXT e catalogo; seis campos textuais disponiveis nessa secao. Verificacao sem copiar conteudo privado para documentos publicos ou alterar originais/templates locais.
- **APROVADO - testes dirigidos finais**: `.venv/Scripts/python.exe -m pytest -q tests/test_pedagogy.py tests/test_template_browser.py`; 11 aprovados em 93,06 s. Modelo cobriu troca com remapeamento, preservacao de texto livre/geometria, origens inativas e recusa de destino sem campos/requisitos.
- **APROVADO - navegador Chromium automatizado e HTTP integrado**: aplicou chamada individual a uma regiao de subtitulo, preservou fonte, salvou e conferiu JSON; verificou grupos de opcoes, trocou Projeto 4 para 5, conferiu filtro das opcoes, preservacao do arquivo antes do save e remapeamento salvo de chamada e foto. Testes existentes de mouse/reabertura passaram. Captura sintetica inspecionada estaticamente; permanece privada em outputs.
- Rodada dirigida inicial teve 23 aprovados e 1 falha: expansao automatica de todos os textos no comando de preenchimento esgotava o espaco do layout sintetico. Mantido o escopo anterior desse comando; todos os textos ficam disponiveis no novo catalogo para aplicacao explicita, sem inserir regioes extras. Verificacao dirigida final acima passou.
- **NAO TESTADO - revisao manual interativa em navegador pela professora**, fotos reais, dispositivos de toque e navegadores alem de Chromium. Inspecao estatica e automacao nao equivalem a revisao manual. Nenhuma verificacao HTTP manual independente.
- **APROVADO - higiene**: `git diff --check` sem erros; arquivos rastreados conferidos. Originais, fotos, banco, catalogo privado, logs e capturas nao integram a alteracao. Sem novas dependencias; permanece a limitacao anterior da versao instalada de pytest.
- **APROVADO - suite automatizada final**: `.venv/Scripts/python.exe -m src.validate`; 51 aprovados, 1 ignorado, zero falhas/erros, exit 0, em 107,73 s. Resumo persistente e JUnit por execucao permanecem em outputs. **NAO TESTADO - caso ignorado**: teste do inicializador que precisa reservar a porta 8501, ocupada no ambiente; nenhum processo existente foi encerrado.


---

## Rastreabilidade de solicitações e implementações

Esta seção acrescenta vínculos aos relatórios anteriores, que permanecem integralmente preservados. Ler em conjunto com [HISTORICO_PROMPTS.md](HISTORICO_PROMPTS.md). IDs DEV são solicitações formais; IDs RETRO são índices retrospectivos. A data do relatório ou do commit não prova a data de recebimento do prompt. Resultados históricos abaixo não foram reexecutados nesta tarefa.

### Índice retrospectivo

<a id="retro-2026-001"></a>

#### RETRO-2026-001 — MVP 1

- Solicitação/objetivo e origem: [RETRO-2026-001 no histórico](HISTORICO_PROMPTS.md#retro-2026-001).
- Evidência anterior: seção **Validação do MVP 1**, neste documento; 2026-11-17 (data do primeiro commit; horário da solicitação não disponível).
- Implementação/arquivos: src/core.py; src/settings.py; app.py; config/catalog.json; tests/test_core.py; tests/test_ui.py. Resumo: Cadastro, importação/classificação manual, revisão, completude e Excel local.
- Verificação histórica: 8 testes e AppTest registrados; não reexecutados nesta tarefa. Revisão de usabilidade pendente.
- Versionamento: `97fd03c`; commit confirmado localmente. As bases e árvores modificadas na ocasião são as registradas na seção legada; não confundir base com entrega.
- Estado: IMPLEMENTADO; TESTADO segundo o relatório legado; VALIDADO MANUALMENTE em navegador: não comprovado; PENDENTE/BLOQUEADO: conforme limites históricos, sem nova validação nesta tarefa.

<a id="retro-2026-002"></a>

#### RETRO-2026-002 — Observabilidade e diagnóstico

- Solicitação/objetivo e origem: [RETRO-2026-002 no histórico](HISTORICO_PROMPTS.md#retro-2026-002).
- Evidência anterior: seção **Validação incremental — logs, diagnóstico e continuidade**, neste documento; 2026-11-17T16:24:22-03:00 (registro da validação).
- Implementação/arquivos: src/observability.py; src/diagnostics.py; src/validate.py; src/core.py; app.py; tests/test_observability.py. Resumo: Logging sanitizado, auditoria transacional/outbox, diagnóstico somente leitura e validador persistente.
- Verificação histórica: 22 testes aprovados e HTTP 200 registrados. Recuperação física e revisão manual permanecem sem comprovação.
- Versionamento: `426db95`; commit confirmado localmente. As bases e árvores modificadas na ocasião são as registradas na seção legada; não confundir base com entrega.
- Estado: IMPLEMENTADO; TESTADO segundo o relatório legado; VALIDADO MANUALMENTE em navegador: não comprovado; PENDENTE/BLOQUEADO: conforme limites históricos, sem nova validação nesta tarefa.

<a id="retro-2026-003"></a>

#### RETRO-2026-003 — Editor visual de templates

- Solicitação/objetivo e origem: [RETRO-2026-003 no histórico](HISTORICO_PROMPTS.md#retro-2026-003).
- Evidência anterior: seção **MVP 2 — etapa 1: editor visual de templates**, neste documento; 2026-11-17T21:43:27-03:00 (registro da validação).
- Implementação/arquivos: src/template_editor/; src/rendering/preview.py; tests/test_templates.py; tests/test_template_browser.py. Resumo: Regiões sobre arte local, movimento/zoom, composição e versões imutáveis de templates.
- Verificação histórica: 39 testes aprovados e Chromium com dados sintéticos registrados. Toque e revisão interativa da professora não comprovados.
- Versionamento: `e90aeee`; consolidação conjunta, sem commit isolado desta subentrega. As bases e árvores modificadas na ocasião são as registradas na seção legada; não confundir base com entrega.
- Estado: IMPLEMENTADO; TESTADO segundo o relatório legado; VALIDADO MANUALMENTE em navegador: não comprovado; PENDENTE/BLOQUEADO: conforme limites históricos, sem nova validação nesta tarefa.

<a id="retro-2026-004"></a>

#### RETRO-2026-004 — Inicializador Windows

- Solicitação/objetivo e origem: [RETRO-2026-004 no histórico](HISTORICO_PROMPTS.md#retro-2026-004).
- Evidência anterior: seção **Inicializador Windows - verificacoes locais**, neste documento; 2026-11-19T20:48:32-03:00 (registro da validação).
- Implementação/arquivos: INICIAR_PORTFOLIOS.bat; INSTALAR_AMBIENTE.bat; iniciar.ps1; scripts/ambiente.ps1; src/launcher.py; tests/test_launcher.py. Resumo: Preparo separado, descoberta de ambiente, health HTTP, navegador e encerramento do processo filho.
- Verificação histórica: 42 testes aprovados e HTTP automatizado registrados. Pip check global reprovado; atualização de pytest bloqueada na ocasião. Duplo clique não validado.
- Versionamento: `e90aeee`; consolidação conjunta, sem commit isolado desta subentrega. As bases e árvores modificadas na ocasião são as registradas na seção legada; não confundir base com entrega.
- Estado: IMPLEMENTADO; TESTADO segundo o relatório legado; VALIDADO MANUALMENTE em navegador: não comprovado; PENDENTE/BLOQUEADO: conforme limites históricos, sem nova validação nesta tarefa.

<a id="retro-2026-005"></a>

#### RETRO-2026-005 — Editor semântico

- Solicitação/objetivo e origem: [RETRO-2026-005 no histórico](HISTORICO_PROMPTS.md#retro-2026-005).
- Evidência anterior: seção **MVP 2 — editor semântico e textos pedagógicos**, neste documento; 2026-11-19T21:46:02-03:00 (registro da validação).
- Implementação/arquivos: src/template_editor/model.py; src/template_editor/ui.py; src/template_editor/editor.js; src/rendering/typography.py; src/rendering/preview.py. Resumo: Vínculos semânticos, estilos tipográficos e composição com precedência individual/global/original.
- Verificação histórica: 48 testes aprovados e 1 ignorado registrados na entrega conjunta. Revisão manual interativa pendente.
- Versionamento: `e90aeee`; consolidação conjunta, sem commit isolado desta subentrega. As bases e árvores modificadas na ocasião são as registradas na seção legada; não confundir base com entrega.
- Estado: IMPLEMENTADO; TESTADO segundo o relatório legado; VALIDADO MANUALMENTE em navegador: não comprovado; PENDENTE/BLOQUEADO: conforme limites históricos, sem nova validação nesta tarefa.

<a id="retro-2026-006"></a>

#### RETRO-2026-006 — Integração de textos pedagógicos

- Solicitação/objetivo e origem: [RETRO-2026-006 no histórico](HISTORICO_PROMPTS.md#retro-2026-006).
- Evidência anterior: seção **MVP 2 — editor semântico e textos pedagógicos**, neste documento; 2026-11-19T21:46:02-03:00 (mesmo registro da entrega semântica).
- Implementação/arquivos: src/pedagogy.py; src/template_editor/ui.py; src/rendering/preview.py; tests/test_pedagogy.py; tests/test_template_browser.py. Resumo: Importação local com origem verificável, edições com histórico e personalização pelo prenome.
- Verificação histórica: Mesma suíte de 48 aprovados/1 ignorado; não é uma segunda execução independente. Arquivos privados ficam fora do Git.
- Versionamento: `e90aeee`; consolidação conjunta, sem commit isolado desta subentrega. As bases e árvores modificadas na ocasião são as registradas na seção legada; não confundir base com entrega.
- Estado: IMPLEMENTADO; TESTADO segundo o relatório legado; VALIDADO MANUALMENTE em navegador: não comprovado; PENDENTE/BLOQUEADO: conforme limites históricos, sem nova validação nesta tarefa.

<a id="retro-2026-007"></a>

#### RETRO-2026-007 — Preenchimento automático de textos

- Solicitação/objetivo e origem: [RETRO-2026-007 no histórico](HISTORICO_PROMPTS.md#retro-2026-007).
- Evidência anterior: seção **Textos automaticos no rascunho do template**, neste documento; 2026-11-20T16:08:12-03:00 (registro da validação).
- Implementação/arquivos: src/template_editor/model.py; src/template_editor/ui.py; src/template_editor/editor.js; tests/test_pedagogy.py; tests/test_template_browser.py. Resumo: Vincular introdução vazia e inserir legendas disponíveis, preservar conteúdo e avisar requisito repetido.
- Verificação histórica: 50 testes aprovados e 1 ignorado registrados. PNG local inspecionado estaticamente; não equivale a revisão manual em navegador.
- Versionamento: `745eb02`; commit confirmado localmente. As bases e árvores modificadas na ocasião são as registradas na seção legada; não confundir base com entrega.
- Estado: IMPLEMENTADO; TESTADO segundo o relatório legado; VALIDADO MANUALMENTE em navegador: não comprovado; PENDENTE/BLOQUEADO: conforme limites históricos, sem nova validação nesta tarefa.

<a id="retro-2026-008"></a>

#### RETRO-2026-008 — Seleção e troca de projetos

- Solicitação/objetivo e origem: [RETRO-2026-008 no histórico](HISTORICO_PROMPTS.md#retro-2026-008).
- Evidência anterior: seção **Selecao de projeto e catalogo de textos no editor**, neste documento; 2026-11-20T18:47:52-03:00 (registro da validação).
- Implementação/arquivos: src/pedagogy.py; src/template_editor/editor.js; src/template_editor/editor.css; src/template_editor/model.py; src/template_editor/ui.py; tests/test_pedagogy.py; tests/test_template_browser.py. Resumo: Catálogo por projeto agrupado, rótulos legíveis, aplicação da chamada e troca de vínculos equivalentes.
- Verificação histórica: 51 testes aprovados e 1 ignorado registrados; Chromium aplicou chamada a subtítulo e trocou projetos. Revisão manual não executada.
- Versionamento: `08210f9`; commit confirmado localmente. As bases e árvores modificadas na ocasião são as registradas na seção legada; não confundir base com entrega.
- Estado: IMPLEMENTADO; TESTADO segundo o relatório legado; VALIDADO MANUALMENTE em navegador: não comprovado; PENDENTE/BLOQUEADO: conforme limites históricos, sem nova validação nesta tarefa.

<a id="retro-2026-009"></a>

#### RETRO-2026-009 — Consolidação no GitHub

- Solicitação/objetivo e origem: [RETRO-2026-009 no histórico](HISTORICO_PROMPTS.md#retro-2026-009).
- Evidência anterior: seção **Preparacao para versionamento no GitHub**, neste documento; 2026-11-20 (datas de commits; horário da solicitação não disponível).
- Implementação/arquivos: Arquivos consolidados no commit e90aeee; conjunto exato verificável por git show --stat e90aeee.. Resumo: Salvar as entregas locais no repositório remoto preservando dados privados.
- Verificação histórica: Registro local: 48 aprovados/1 ignorado antes do envio; saída de push disponível nesta conversa. Não houve nova consulta remota nesta tarefa.
- Versionamento: `e90aeee`; consolidação conjunta, sem commit isolado desta subentrega. As bases e árvores modificadas na ocasião são as registradas na seção legada; não confundir base com entrega.
- Estado: IMPLEMENTADO; TESTADO segundo o relatório legado; VALIDADO MANUALMENTE em navegador: não comprovado; PENDENTE/BLOQUEADO: conforme limites históricos, sem nova validação nesta tarefa.

<a id="dev-2026-001"></a>

### DEV-2026-001 — Protocolo permanente de rastreabilidade

#### Identificação

- Registro: 2026-11-21T10:17:03-03:00, America/Sao_Paulo. Data do pedido: 2026-11-21; horário de recebimento não verificável.
- Histórico e prompt: [DEV-2026-001](HISTORICO_PROMPTS.md#dev-2026-001), anexo disponível e sanitizado.

#### Solicitação do usuário

- Objetivo: continuidade verificável entre prompts, requisitos, implementação, arquivos, testes, problemas, commits e pendências.
- Requisitos: preservar todo o histórico, criar retrospectiva sem inventar prompts, atualizar instruções permanentes, proteger dados privados e não modificar funcionalidades.
- Critérios de aceitação: IDs únicos, referências recíprocas e links locais válidos, nenhuma duplicação de relatórios completos, resultados separados por tipo de verificação e nenhum commit/push sem autorização.

#### Implementação realizada

- Criado: `docs/HISTORICO_PROMPTS.md` com a primeira solicitação formal, prompt integral sanitizado e nove registros retrospectivos.
- Modificados: `AGENTS.md`, `README.md`, `.gitignore` e este `docs/VALIDACAO.md`.
- Decisões: reservar IDs DEV e RETRO separados; aproveitar a documentação legada por referência; distinguir prompts indisponíveis e disponíveis no contexto; usar âncoras explícitas recíprocas. A única inclusão na lista permitida do Git é o novo Markdown público revisado.
- Corrigida a regra antiga que impedia declarar conclusão local antes de commit: agora distingue conclusão local, commit e envio. A solicitação atual proíbe commit e push; nenhuma funcionalidade, teste da aplicação ou dado local de negócio foi alterado.
- Instruções de AGENTS.md orientam o agente quando ele abre este repositório. Não existe captura de prompts em segundo plano nem acesso automático a outras conversas.

#### Verificação

- **APROVADO — inspeção inicial**: AGENTS.md, README, arquitetura, validação integral, Git recente, nomes dos testes, resumo persistente anterior e logs locais consultados. Diagnóstico executado com `.venv/Scripts/python.exe -m src.diagnostics`, em modo somente leitura do banco; resultado técnico permaneceu privado. Nenhum detalhe interno do SQLite é reproduzido neste novo registro.
- **NÃO TESTADO nesta intervenção — suíte da aplicação**: alteração somente documental e de inclusão no Git; nenhuma mudança funcional. Último resumo disponível: 51 aprovados, 1 ignorado, exit 0, conclusão 2026-11-20T21:49:31.671737+00:00, base de teste `745eb02`. É evidência histórica da árvore então modificada, não teste novo do HEAD atual.
- **NÃO TESTADO — HTTP e revisão manual em navegador**: não executados nesta intervenção. Revisão documental/inspeção estática não equivale a validação manual do produto.
- Problemas identificados e tratados: histórico sem IDs; novo Markdown inicialmente excluído pela regra geral; instrução antiga incompatível com entrega local sem commit. Tratados por índice, exceção específica e ajuste de AGENTS.md. Pendências visuais anteriores continuam abertas; não foram corrigidas ou reclassificadas como aprovadas.
- Verificação estrutural documental: resultados efetivamente executados serão acrescentados em adendo abaixo.

#### Versionamento

- Commit inicial/base: `08210f9438652a11acb0568016318063f3c4d1b1`; branch `main`; árvore inicialmente limpa.
- Commit final: inexistente. Commit e envio não autorizados; nenhum stage, commit, fetch ou push nesta intervenção.
- Novo arquivo não rastreado esperado: `docs/HISTORICO_PROMPTS.md`; os outros quatro arquivos listados acima permanecem modificados localmente. Scripts e relatórios de verificação somente em outputs, ignorados e não destinados ao versionamento.
- Nenhuma alteração em código da aplicação, dependências, testes ou arquivos privados é incluída nesta entrega.

#### Estado final

- IMPLEMENTADO: sim, protocolo documental local; sem commit.
- TESTADO: verificação estrutural documental em adendo; suíte da aplicação NÃO TESTADA nesta tarefa.
- VALIDADO MANUALMENTE: revisão documental estática; navegador NÃO TESTADO.
- PENDENTE: decisão do usuário sobre versionamento; revisão visual e limitações históricas do aplicativo não resolvidas nesta tarefa.
- BLOQUEADO: não; ausência de autorização de commit é uma restrição de escopo respeitada.

#### Adendo de verificação documental — 2026-11-21T10:17:33-03:00

- **APROVADO — verificação automatizada documental**: `.venv/Scripts/python.exe outputs/check_trace_docs.py`; 10 IDs definidos uma vez por documento (1 formal e 9 retrospectivos), referências recíprocas e 39 links relativos válidos. Prompt formal conferido integralmente com o anexo após a substituição do caminho privado.
- **APROVADO — preservação**: os 31608 bytes anteriores de VALIDACAO.md permanecem como prefixo idêntico; SHA-256 do prefixo `f80dee6b2593d17ea041dd9326825021821d5de38f3f14790649a53c3e1ed5f5`. Nenhuma seção histórica foi removida ou reescrita.
- **APROVADO — revisão de privacidade e Git**: inspeção documental e checagem de padrões sem caminhos absolutos sensíveis, credenciais ou e-mails nos textos novos; sem reprodução de conteúdo pedagógico privado ou dados do SQLite. Arquivos privados continuam ignorados; nenhum arquivo preparado no index, HEAD inalterado e nenhuma mudança no código da aplicação. Checagem de padrões complementa a revisão, sem pretender detectar todo segredo possível.
- **APROVADO — inspeção estática documental**: conferidas amostras do histórico, correspondência com commits locais, instruções permanentes e distinção entre teste antigo, teste atual e revisão de produto. Sem revisão manual em navegador.
- Corrigida durante a revisão uma perda de acentuação na primeira escrita deste adendo pelo pipe PowerShell/Python; regravado em UTF-8 por patch, sem tocar o prefixo histórico. Checagem documental repetida após a correção.
- Estado confirmado: IMPLEMENTADO localmente; TESTADO (documentação) APROVADO; VALIDADO MANUALMENTE no produto NÃO TESTADO; PENDENTE apenas versionamento por decisão do usuário e pendências históricas fora do escopo; BLOQUEADO não. A consulta diagnóstica gerou somente artefato local ignorado.

<a id="dev-2026-002"></a>

### DEV-2026-002 — Consolidação autorizada no GitHub

- **Identificação:** registro 2026-11-21T10:20:33-03:00, America/Sao_Paulo; [prompt e autorização](HISTORICO_PROMPTS.md#dev-2026-002). Pedido: salvar a entrega documental anterior no GitHub para continuidade.
- **Solicitação e critérios:** revisar documentação, preservar privacidade e histórico, executar checagem pertinente, criar commit e enviar à main do origin configurado. Nenhuma mudança funcional solicitada.
- **Implementação:** consolidação de DEV-2026-001; criados HISTORICO_PROMPTS.md e vínculos correspondentes; modificados AGENTS.md, README.md, .gitignore e VALIDACAO.md. Nesta continuação, atualizado o próximo ID e esclarecida a autorização posterior, sem apagar a restrição inicial histórica.
- **Verificação:** diagnóstico somente leitura reexecutado; resultado mantido localmente. Verificação estrutural documental cobre IDs e referências recíprocas, links, prompt sanitizado, privacidade, prefixo histórico e ausência de mudanças no código. O comando e resultado observado são registrados em adendo antes do commit. Suíte da aplicação, HTTP e revisão manual em navegador: **NÃO TESTADO** nesta intervenção documental.
- **Problemas/correções:** restrição antiga de não versionar precisava ser situada na intervenção original; esclarecida em AGENTS.md e neste adendo. Nenhum dado privado será incluído no stage.
- **Versionamento:** base `08210f9438652a11acb0568016318063f3c4d1b1`, branch main; árvore inicialmente modificada pela tarefa documental anterior. Commit de entrega identificável por `git log -1 --format=%H --grep=DEV-2026-002`; hash final a consultar após criação, evitando autorreferência. Novo arquivo antes do stage: docs/HISTORICO_PROMPTS.md; quatro outros arquivos modificados. Não se declara push concluído neste registro anterior à operação.
- **Estado no registro:** IMPLEMENTADO localmente; TESTADO documentalmente conforme adendo; VALIDADO MANUALMENTE no navegador: NÃO TESTADO; PENDENTE de executar/verificar commit e envio; BLOQUEADO não. Pendências funcionais históricas permanecem fora do escopo. Autorização do usuário para commit e push disponível nesta solicitação.

- **APROVADO — adendo de verificação, 2026-11-21T10:21:15-03:00:** `.venv/Scripts/python.exe outputs/check_trace_docs.py` retornou 0; 11 IDs, 42 links relativos, referências recíprocas, prompt sanitizado e prefixo histórico de 31608 bytes conferidos. Nenhuma mudança no código da aplicação e nenhum arquivo privado no conjunto da entrega. Somente os cinco arquivos documentais identificados serão preparados para commit.

#### Adendo de DEV-2026-002 — confirmação posterior

Em 2026-11-21T11:12:15-03:00, `git log -1` confirmou o commit `6b1c59108096393c20120672081232382f224d6e`, e `git rev-parse origin/main` retornou o mesmo hash. O envio foi confirmado na entrega anterior; a referência local não substitui nova consulta ao servidor. A árvore estava limpa antes da reiteração seguinte. Resolvida a pendência histórica de commit/envio; os resultados anteriores permanecem preservados.

<a id="dev-2026-003"></a>

### DEV-2026-003 — Conferência após reenvio do pedido

- **Identificação:** registro 2026-11-21T11:12:15-03:00, America/Sao_Paulo; [origem, prompt integral por referência e critérios](HISTORICO_PROMPTS.md#dev-2026-003).
- **Solicitação:** o anexo repete integralmente DEV-2026-001. Confirmar o protocolo já implementado, sem renumerar sua primeira solicitação nem duplicar as retrospectivas. Manter a restrição explícita de novo commit e envio.
- **Implementação:** somente docs/HISTORICO_PROMPTS.md e docs/VALIDACAO.md atualizados; registrado o reenvio, reservado DEV-2026-003, indicado o próximo ID e acrescentada a confirmação posterior de DEV-2026-002. AGENTS.md e as funcionalidades já atendiam ao escopo.
- **Verificação observada:** **APROVADO — inspeção e comparação automatizada inicial:** hashes SHA-256 dos anexos iguais; commit/base e origin/main local correspondentes; árvore inicialmente limpa. Verificação documental final em adendo abaixo. Suíte da aplicação, HTTP e revisão manual em navegador: **NÃO TESTADO**, pois não houve mudança funcional.
- **Problemas/correções:** estados pré-commit do registro anterior precisavam de evidência posterior; acrescentado adendo, preservando os estados históricos. Limites de reconstrução permanecem: prompts antigos indisponíveis são resumos técnicos identificados, sem inventar texto ou horários.
- **Git:** base `6b1c59108096393c20120672081232382f224d6e`, branch main; dois documentos modificados nesta entrega; nenhum arquivo novo destinado ao Git, nenhum stage, commit ou push nesta intervenção.
- **Estado:** IMPLEMENTADO sim; TESTADO documentalmente conforme adendo; VALIDADO MANUALMENTE no navegador não; PENDENTE versionamento desta revalidação e pendências históricas da aplicação; BLOQUEADO não. Protocolo aplicado em tarefas futuras pela leitura de AGENTS.md e atualização recíproca dos dois registros.

- **APROVADO — verificação documental automatizada, 2026-11-21T11:12:41-03:00:** `.venv/Scripts/python.exe outputs/check_trace_repeat.py`, exit 0; 12 IDs únicos por documento, referências recíprocas e 46 links relativos válidos; prompt integral sanitizado conferido com o original. Preservado o prefixo completo de VALIDACAO.md do commit-base, comparado após normalização CRLF/LF (51385 bytes, SHA-256 `232fc1823235d2b256fe93bd1075c97ffe9aad15073b16f70ca1bfb5f35d9f8c`). Checagem de padrões de privacidade aprovada; somente dois documentos alterados, index vazio, nenhum arquivo não rastreado e HEAD inalterado. Scripts de conferência são locais e ignorados. Não constitui teste funcional nem revisão em navegador.

<a id="dev-2026-004"></a>

### DEV-2026-004 — Registro de decisões futuras de produto

- **Identificação:** registro 2026-11-21T11:15:50-03:00, America/Sao_Paulo; [prompt integral e sete requisitos planejados](HISTORICO_PROMPTS.md#dev-2026-004).
- **Solicitação e critérios:** registrar as sete decisões para o próximo prompt, sem implementar funcionalidades nem declarar que estão implementadas ou validadas. Incluem prévia em tempo real, altura automática preservando fonte, fundos transparentes, seletor de aluno, personalização pelo aluno selecionado, detecção de transbordamento sem cortes/redução automática da fonte e preservação de coordenadas/conteúdo.
- **Implementação documental:** somente docs/HISTORICO_PROMPTS.md e docs/VALIDACAO.md atualizados; reservado DEV-2026-004 e indicado DEV-2026-005 como próximo ID. Nenhuma alteração na aplicação, nos templates ou nos dados locais. Sem nova decisão de arquitetura nesta intervenção.
- **Verificação:** checagem estrutural documental pertinente; resultado observado em adendo. Suíte da aplicação, verificação HTTP e revisão manual em navegador: **NÃO TESTADO**; nenhum dos sete requisitos foi implementado ou validado nesta tarefa.
- **Problemas/correções:** nenhuma correção funcional executada; pendências visuais históricas permanecem abertas. Eventual comportamento já existente deverá ser verificado na futura intervenção, sem inferir aprovação deste registro.
- **Git:** base `6b1c59108096393c20120672081232382f224d6e`, branch main; árvore inicialmente modificada nos mesmos dois documentos por DEV-2026-003. Alterações anteriores preservadas; sem stage, novo commit ou push; nenhum arquivo novo destinado ao Git.
- **Estado documental:** IMPLEMENTADO sim, somente registro; TESTADO conforme adendo; VALIDADO MANUALMENTE no navegador não; PENDENTE versionamento local; BLOQUEADO não. **Estado de produto: sete requisitos PLANEJADOS, com implementação e validação pendentes, aguardando o próximo prompt de desenvolvimento.**

- **APROVADO — verificação documental automatizada, 2026-11-21T11:16:21-03:00:** `.venv/Scripts/python.exe outputs/check_product_decisions.py`, exit 0; 13 IDs únicos por documento, referências recíprocas, 49 links relativos válidos e sequência dos sete requisitos conferidos. Histórico de VALIDACAO.md anterior a esta intervenção preservado como prefixo após normalização CRLF/LF; checagem de padrões de privacidade aprovada, apenas os dois documentos alterados, index vazio e HEAD inalterado. Esta aprovação se refere exclusivamente à documentação, sem validação dos requisitos de produto.


<a id="dev-2026-005"></a>

### DEV-2026-005 - Editor em tempo real e personalizacao

- Registro: 2026-11-21T11:19:55-03:00; [prompt, requisitos e criterios](HISTORICO_PROMPTS.md#dev-2026-005).
- Base `6b1c59108096393c20120672081232382f224d6e`; arvore inicialmente modificada nos dois documentos de rastreabilidade. Sem stage, commit ou push autorizado.
- Inspecao inicial: editor exige preview explicito; ja existem seletor de aluno e precedencia individual/global/original. Tipografia compartilha medidas mas corta excedente com alerta. Logs consultados: erro historico do inicializador, sem novo erro recente identificado. Diagnostico somente leitura executado; artefato mantido privado.
- Estado: IMPLEMENTADO em andamento; TESTADO pendente; VALIDADO MANUALMENTE nao; PENDENTE implementacao e suite; BLOQUEADO nao. Resultados e arquivos finais em adendo.


<a id="dev-2026-007"></a>

### DEV-2026-007 — Missão DIPE V5

- Registro: 2026-12-09T17:21:41-03:00; [prompt e critérios](HISTORICO_PROMPTS.md#dev-2026-007). Base 8284f5d685e9d259372d739917051a4a970b8e85; árvore inicialmente modificada em seis arquivos preservados.
- APROVADO: diagnóstico somente leitura confirmou 26 alunos, 28 requisitos e zero auditorias pendentes; fonte privada em outputs.
- Estado inicial: testes automatizados em execução; HTTP e revisão manual: NÃO TESTADO. IMPLEMENTADO parcial; TESTADO pendente; VALIDADO MANUALMENTE não; PENDENTE fases 1–6; BLOQUEADO não.


<!-- DEV-2026-007-delivery -->

#### DEV-2026-007 — entrega local e verificações observadas

- Registro deste adendo: 2026-12-09T18:28:46-03:00; base de testes `8284f5d685e9d259372d739917051a4a970b8e85`, árvore modificada. Conclusão da suíte: 2026-12-09T18:28:21.295121-03:00; data de teste distinta de registro/commit.
- **APROVADO — teste automatizado:** `python -m src.validate`, 79 aprovados, 1 ignorado, zero falhas/erros, exit 0; stdout/stderr consolidados em FEEDBACK_ATUAL/DEV_TESTS.txt, JUnit e resumo por execução em outputs. Caso ignorado: porta necessária ao teste do inicializador ocupada; processo existente preservado.
- **APROVADO — composição/arquivos locais:** 26/26 versões privadas, 13 módulos e 13 páginas PDF cada; leitor PDF estrito, inventários SHA-256 e 26 fingerprints da fonte conferidos. Nenhum placeholder técnico ou transbordamento final. Evidências obrigatórias aprovadas: 3/676; não equivalem a completude pedagógica.
- **APROVADO — preservação:** banco escolar logicamente idêntico ao backup inicial consistente; 34 JSONs de templates preexistentes byte a byte iguais. Sem migração do banco escolar; autenticação em SQLite privado separado. Origens/fotos não removidas.
- **APROVADO — HTTP operacional local:** portal, manifesto autorizado de 13 módulos, PDF e logout; nenhum conteúdo identificável copiado ao relatório. **APROVADO — navegador automatizado sintético:** Chromium móvel/desktop, editor, Smart Layout, salvar/trocar módulo, portal, índice, progresso, Lightbox, download e movimento reduzido. **NÃO TESTADO — revisão manual por pessoa**, aparelhos físicos, Firefox/WebKit e runtime Cloudflare real.
- **APROVADO — inspeção estática:** 51 requisitos sem remoções; âncoras/referências recíprocas e histórico preservado após normalização de BOM/quebras de linha. Auditoria de candidatos e 106 blobs históricos sem nomes completos atuais ou padrões de segredo auditados. Não é certificação universal de ausência de dados sensíveis.
- Problemas e correções efetivos: timeout frio de Excel (3s para 30s no AppTest, mantendo asserções); descoberta indevida de testes no backup (testpaths explícito); corrida na asserção de troca de módulo (espera pelo valor após rerun); 38 ajustes tipográficos observados no checkpoint anterior; distribuição central da primeira foto que fragmentava o espaço (células reservadas e três colunas para seis fotos); templates manuais parciais receberam somente regiões ausentes, com avisos e sem mover as anteriores.
- Resultados intermediários preservados: primeira validação 59 aprovados/1 falha/1 ignorado; sua execução se sobrepôs ao início de alterações, portanto não é baseline imutável. Rodada de coleta: 3 erros de cópias do backup. Rodada seguinte: 71 aprovados/1 falha/1 ignorado por sincronização do teste. Checkpoint posterior: 74 aprovados/1 ignorado. Falhas do primeiro ensaio Worker vieram das diferenças de headers do navegador; emulação agora usa a fronteira Request/Response de servidor, sem alegar runtime Cloudflare.
- **REPROVADO — pip check do ambiente herdado:** conflitos de pacotes externos ao projeto; pytest instalado abaixo da faixa declarada. Nenhuma atualização global feita. Reprodução em ambiente limpo: **NÃO TESTADO**.
- Implementação/arquivos: novos módulos de composição, autenticação, servidor, CLI, Studio e Smart Layout; frontend compartilhado web/; preparação cloudflare/; testes/pytest.ini; documentação inglesa e matriz. Lista integral de criados/modificados no relatório privado. README, arquitetura e histórico anteriores preservados. Logs, SQLite, originais, saídas e credenciais fora do Git.
- **IMPLEMENTADO:** parcial no escopo global R01–R51; núcleo local funcional. **TESTADO:** sim, no escopo acima. **VALIDADO MANUALMENTE:** não. **PENDENTE:** revisão dos layouts manuais dos módulos 1/5, aceitação visual/pedagógica dos 26, camadas profundas/transições avançadas, aparelhos físicos, retenção/remoção e integração/publicação Cloudflare. **BLOQUEADO:** implantação pública e alteração física do Playbook central, por autorização específica ainda ausente; não impedem esta entrega local.
- Git: checkpoint e envio de código/documentação não sensíveis autorizados pelo anexo; resultado final será registrado em adendo posterior à operação. Não declarar esta composição como 26 portfólios homologados.

- Adendo de evidência em 2026-12-09T18:31:57-03:00: rodada intermediária com 78 aprovados/1 falha/1 ignorado por expectativa antiga do rótulo; corrigida para rótulo pedagógico legível e adicionada asserção explícita do field_id, sem remover a conferência persistida. Suíte final: 79 aprovados/1 ignorado, 291,86 s, exit 0. Teste dirigido da nova tela de composição/exportação: 1 aprovado, 14,39 s.


#### Git approval checkpoint ? 2026-12-09T18:36:20-03:00

- **BLOQUEADO ? commit/envio:** a revisão automática rejeitou o comando de commit por não reconhecer confirmação explícita confiável para o commit específico DEV-2026-007. A autorização de versionamento lida no anexo foi registrada; o bloqueio da ferramenta exige confirmação adicional nesta conversa. Pedido de confirmação apresentado ao usuário. Nenhuma tentativa de contornar a rejeição.
- **APROVADO ? preparação do índice:** 45 arquivos de código/documentação revisados e preparados; diff --cached --check sem erros. HEAD permanece `8284f5d685e9d259372d739917051a4a970b8e85`. Nenhum commit novo, nenhum envio remoto. Saídas privadas, dados e credenciais ignorados.
- Entrega local permanece funcional e testada; este bloqueio de versionamento não altera os resultados de testes, preservação ou composição. Alterções locais estão prontas para revisão e consolidação após confirmação.


#### DEV-2026-007 - Git authorization received - 2026-12-09T19:19:04-03:00

- APROVADO - authorization: the user selected option `1`, explicitly authorizing the 45-file commit and push to `origin/main`. The previous automatic-review rejection remains recorded as history.
- APROVADO - staged structural check: `git diff --cached --check`, exit 0; 45 staged paths, no unstaged tracked changes observed. Commit and remote verification pending execution. No application tests rerun for this Git-only continuation. [Request record](HISTORICO_PROMPTS.md#dev-2026-007).


#### DEV-2026-007 - verified Git checkpoint - 2026-12-09T19:20:14-03:00

- APROVADO - local commit: `1b6846085c6c440e182531ae4d78697169f0f359`, created at `2026-12-09T19:19:12-03:00`, consolidates the 45 reviewed files on base `8284f5d685e9d259372d739917051a4a970b8e85`.
- APROVADO - remote: normal `git push origin main`, exit 0; direct `git ls-remote origin refs/heads/main`, exit 0, returned exactly `1b6846085c6c440e182531ae4d78697169f0f359`. Working tree was clean after the implementation commit; no eligible untracked files observed.
- The explicit user authorization resolved the earlier automatic-review block for Git only. Private data/credentials remain outside Git. No deployment performed.
- This documentary addendum and the updated R40 evidence will be consolidated separately; its own hash is intentionally not embedded here. Final remote hash is recorded in the private delivery report after verification.
- IMPLEMENTADO: partial overall scope unchanged. TESTADO: application suite previously 79 passed/1 skipped; not rerun for this documentary continuation. VALIDADO MANUALMENTE: no. PENDENTE: manual/pedagogical/visual acceptance and cloud work as listed above. Git commit/push blocker resolved. [Request record](HISTORICO_PROMPTS.md#dev-2026-007).
