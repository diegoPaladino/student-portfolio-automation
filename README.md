# DIPE — Dynamic Interactive Portfolio Engine

Current delivery, DEV-2026-017: all 26 real portfolios, original codes and PDFs
are published and remotely verified. Publication and institutional permissions
were explicitly declared by the responsible operator; no independent audit is
claimed. R2 stays private and delivery remains individual. See the
[publication evidence](docs/VALIDACAO.md#dev-2026-017). The DEV-2026-015 status
below records preparation before this authorized publication.

DEV-2026-015 changes the existing Cloudflare portal to a universal address and
four-character code, with server HMAC lookup and the existing private sessions.
The paired-link description below is historical. Real portfolios remain prepared
and publication-gated; see [current access boundary](docs/PAIRED_PRODUCTION_ACCESS.md#universal-access--dev-2026-015)
and [observed validation](docs/VALIDACAO.md#dev-2026-015).

Local authoring and private digital storytelling for individualized early-childhood portfolios. DIPE V5 reuses the Python/Streamlit/SQLite Studio and adds a shared web Experience, evidence-aware composition, private versioned exports, individual raster PDFs and server-authorized access.

**Delivery state:** local implementation and automated validation; human portfolio acceptance and public cloud deployment remain separate steps. Generated files do not certify pedagogical completeness. No student data, artwork, credentials or private releases belong in this repository.

DEV-2026-013 prepares the existing 26 real releases privately and introduces a
secret individual link plus an accessible four-character code. Full-structure
synthetic Cloudflare homologation and an empty isolated production portal remain
separate from real publication. See [paired access and gated publication](docs/PAIRED_PRODUCTION_ACCESS.md)
and [dated evidence](docs/VALIDACAO.md#dev-2026-013). No real upload or message
distribution is authorized by technical test success.

- [Architecture](docs/ARCHITECTURE.md), [technical mechanisms](docs/TECHNICAL_MECHANISMS.md) and [research limitations](docs/RESEARCH_NOTES.md).
- [Local run and homologation](docs/DEPLOYMENT.md), [security](docs/SECURITY.md) and [cloud handoff](docs/CLOUD_INFRASTRUCTURE_HANDOFF.md).
- [Validation](docs/VALIDATION.md), [51-requirement acceptance matrix](docs/ACCEPTANCE_MATRIX.md) and [development traceability](docs/HISTORICO_PROMPTS.md#dev-2026-007).

```powershell
.\.venv\Scripts\python.exe -m src.launcher
.\.venv\Scripts\python.exe -m src.experience_server
.\.venv\Scripts\python.exe -m src.validate
```

Experience opens at `http://127.0.0.1:8787/` after explicit private composition/activation and credential issuance. See the deployment guide before generating or delivering access keys. Synthetic browser evidence is stored locally; real family portfolios are never demonstration assets.

## Preserved MVP 1 documentation

### External evidence production (DEV-2026-008)

The Studio's **Reconciliar fotografias** page adds read-only external-drive reconciliation, a measured optimization pilot, resumable ingestion of private derivatives and explicit consolidated approval. Source classification never silently becomes formal approval. Existing reviews and templates are preserved; ambiguous identities and unknown filenames stay in review. See the [operator workflow and ERE/AMO mechanisms](docs/EVIDENCE_RECONCILIATION.md) and [observed validation](docs/VALIDACAO.md#dev-2026-008). No push or public deployment is part of this intervention.

The following sections document previous stages. Historical statements about absent PDF/batch/portal functionality are superseded by the V5 implementation and its scoped validation linked above; they remain here to preserve project history.

# Portfólios pedagógicos 2026 — MVP 1

Aplicação local para cadastro, organização e aprovação de fotografias. Os documentos originais permanecem intactos. Não gera PDFs nem publica informações.

## Instalar e executar no Windows

Na primeira execucao, abra `INSTALAR_AMBIENTE.bat`. Depois use
`INICIAR_PORTFOLIOS.bat` para abrir o dashboard automaticamente no navegador.
Mantenha a janela aberta. Para encerrar, salve rascunhos e pressione **Ctrl+C
nessa janela**. Fechar somente a aba do navegador nao encerra o servidor.

O preparo procura o ambiente ativo (`VIRTUAL_ENV`) e ambientes na raiz com
`pyvenv.cfg`, independentemente do nome. Sem ambiente, cria `.venv` com Python
3.11 ou superior disponivel no PATH, aproveitando pacotes do Python de origem
via `--system-site-packages`. Mantenha esse Python instalado. Se faltarem
requisitos, o instalador usa pip e exige rede. O uso cotidiano nunca instala
pacotes. Pytest e ferramenta de desenvolvimento: sua versao nao bloqueia o uso
cotidiano; instale requirements.txt para adequar o ambiente de testes.

O inicializador executa `app.py` em 127.0.0.1, escolhendo porta entre 8501 e 8600.
Aguarda HTTP 200/ok antes de solicitar abertura do navegador. Se ele nao abrir,
use o endereco exibido. Outra execucao reutiliza a instancia do inicializador.
Servidores iniciados manualmente nao possuem essa identidade: encerre-os antes
de migrar para o novo inicializador, pois podem usar o mesmo banco. Outros
aplicativos nao sao encerrados. Nao apague outputs/launcher.lock ou
outputs/launcher.port durante o uso. A porta e removida no encerramento normal.
Evite fechar a janela a forca; use Ctrl+C para finalizar tambem o processo filho.

Falhas ficam em logs/errors.log (ou PORTFOLIO_LOG_DIR), sem saida bruta do
Streamlit. `iniciar.ps1` usa o mesmo fluxo. E necessario acesso de escrita ao
projeto. Python continua necessario: nao se trata de executavel independente.

Alternativa tecnica apos o preparo:

```powershell
.\.venv\Scripts\python.exe -m src.launcher
.\.venv\Scripts\python.exe -m src.launcher --check
```

1. Abra **Alunos** e clique em **Importar lista original de alunos**. Importações repetidas não duplicam matrículas; nomes existentes só mudam pela edição explícita.
2. Em **Importar e classificar**, selecione fotografias ou informe uma pasta local. A importação por pastas percorre subpastas. JPEG, PNG e WEBP são aceitos, até 30 MB cada.
3. Confira a prévia, escolha a criança e o campo pedagógico e associe. Toda classificação é manual; não existe reconhecimento facial nem inferência de identidade pelo arquivo.
4. Em **Revisar evidências**, escolha a situação e salve. Só **Aprovada** conta. Para substituir uma foto, desvincule a anterior e classifique outra.
5. Consulte o aluno, a turma e baixe o Excel em **Relatório de pendências**.

Cada aluno precisa de 20 fotos nos projetos, quatro na síntese e uma no encerramento. A síntese aceita seis fotos, mas as duas adicionais não aumentam o denominador de 25. Uma foto não pode preencher dois campos do mesmo aluno. Pode ser associada a alunos diferentes, mediante conferência manual.

## Dados locais e cópia de segurança

SQLite: `data/portfolio.sqlite3`. Originais importados: `data/images/`, com nomes internos por hash e caminhos relativos. As origens não são alteradas. Pré-visualizações são reduzidas em memória, corrigindo a orientação EXIF. A importação não remove metadados dos originais.

Feche o aplicativo antes de copiar **toda a pasta data**, preservando banco e imagens juntos. Para restaurar, feche o aplicativo e restaure essa pasta. `PORTFOLIO_DATA_DIR` permite escolher outro diretório persistente antes de iniciar. Não compartilhe banco, fotos, lista de alunos ou relatórios; use conta Windows protegida e proteção de disco. O banco não é criptografado pela aplicação. Excel contém nomes, sem matrículas.

## Verificar

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

Testes usam apenas dados sintéticos e diretórios temporários. A aplicação é local e não usa serviços externos. Instalar dependências exige acesso ao repositório de pacotes, mas não envia dados pedagógicos.

Consulte `docs/PRD_PORTFOLIO_2026.md`, `docs/ARQUITETURA.md` e `docs/PLANO_MVPS.md`. Pasta `outputs` fica reservada às saídas futuras; relatórios atuais são baixados pelo navegador. Pasta `images` fica reservada a recursos visuais futuros, sem fotografias reais.

## Logs, diagnóstico e validação contínua

Os logs locais ficam em `logs/app.log` (eventos e erros), `logs/errors.log` (ERROR/CRITICAL) e `logs/audit.jsonl` (operações confirmadas). Cada linha é JSON, com data/hora e fuso. Consulte os erros recentes no PowerShell:

```powershell
Get-Content .\logs\errors.log -Tail 30
Get-Content .\logs\audit.jsonl -Tail 30
python -m src.diagnostics
python -m src.validate
```

Use o Python do ambiente virtual, se criado (`.\.venv\Scripts\python.exe -m src.diagnostics`, por exemplo). O diagnóstico grava `outputs/diagnostico.json`: versão-base Git, Python, sistema operacional, acesso de leitura ao banco, contagens, auditorias pendentes, resumo de testes disponível e erros recentes sanitizados. Não inicializa banco ausente. A versão Git identifica o último commit; alterações locais ainda não commitadas devem ser consideradas ao comparar resultados. O relatório não contém nomes, matrículas, fotos, conteúdo de arquivos, stack ou caminhos pessoais. Pode ser gerado em outro destino com `--output`.

`python -m src.validate` executa toda a suíte, retorna o código de saída do pytest e preserva resultados em `outputs/test-summary-<execução>.json`, o resumo mais recente em `outputs/test-summary.json` e JUnit XML local por execução. O XML pode conter detalhes técnicos de testes; não o publique automaticamente. `python -m pytest -q` continua disponível, mas não atualiza o resumo persistente. Nenhum desses comandos marca uma validação manual como concluída.

`docs/VALIDACAO.md` mantém entradas históricas com comandos e resultados observados. **APROVADO** significa verificação realizada com sucesso; **REPROVADO**, falha observada; **NÃO TESTADO**, sem execução; **BLOQUEADO**, execução impedida. Consulte a entrada mais recente e suas pendências antes de mudar o código. Registros anteriores não são substituídos.

O [histórico de prompts](docs/HISTORICO_PROMPTS.md) relaciona solicitações, critérios de aceitação, implementações e commits à [rastreabilidade das validações](docs/VALIDACAO.md#rastreabilidade-de-solicitações-e-implementações). O protocolo permanente está em [AGENTS.md](AGENTS.md). Prompts são registrados pelo agente a partir do contexto disponível, com sanitização de dados privados; conversas anteriores não são recuperadas automaticamente.

Configuração por variáveis de ambiente, definida antes de iniciar o processo:

```powershell
$env:PORTFOLIO_LOG_LEVEL = 'WARNING'
$env:PORTFOLIO_LOG_MAX_BYTES = '2097152'
$env:PORTFOLIO_LOG_BACKUPS = '5'
python -m streamlit run app.py --server.address 127.0.0.1 --browser.gatherUsageStats false
```

Níveis: DEBUG, INFO (padrão), WARNING, ERROR, CRITICAL ou OFF. OFF desativa os logs técnicos; a auditoria transacional continua ativa. Cada arquivo tem limite padrão de 2 MiB e cinco cópias rotacionadas; uma linha individual pode ultrapassar o limite. Retenção é por número de arquivos, não por dias. `PORTFOLIO_LOG_DIR` altera o destino. Quando `PORTFOLIO_DATA_DIR` aponta para outra pasta, o padrão de logs passa a ser `<pasta de dados>/logs`. Reinicie o aplicativo após alterar as variáveis.

Logs usam mensagens de um catálogo fechado e nunca interpolam dados recebidos. Exceções técnicas guardam tipo e sequência de módulos/linhas, sem mensagem original, argumentos, código-fonte ou caminhos. `correlation_id` conecta falhas de uma chamada de serviço. O shutdown só é detectado quando o processo Python encerra normalmente; fechar a aba ou encerrar à força não garante evento.

Auditoria distingue recebimento, classificação, aprovação, rejeição, desvinculação, substituição confirmada e geração de Excel. “Relatório exportado” confirma bytes Excel gerados; não confirma que o navegador salvou o download. Clique em **Gerar relatório Excel atualizado** para preparar o arquivo; navegar ou reexecutar a tela não gera exportações repetidas. O download conserva a versão preparada até nova geração.

Eventos pendentes ficam no SQLite se houver falha na escrita do JSONL e são tentados novamente no próximo acesso bem-sucedido ao banco. O banco é a fonte de verdade. Uma interrupção entre escrita do JSONL e confirmação da entrega pode repetir uma linha com o mesmo `event_id`; consumidores devem deduplicar pelo identificador dentro do mesmo banco. Rotação limita o JSONL; o histórico e o outbox permanecem no SQLite. Uso suportado: um processo local do aplicativo. Não abrir vários servidores escrevendo nos mesmos logs.

## Editor de Templates — MVP 2, etapa 1

O editor agora oferece vínculos pedagógicos, edição global/individual com histórico e controles tipográficos. Consulte o [guia do editor semântico](docs/EDITOR_SEMANTICO.md) para o fluxo completo, restauração e limites.

Abra **Editor de Templates** no menu. A arte deve estar pronta: esta aplicação não gera fundos Low Poly 3D.

1. Expanda **Criar template a partir de uma arte**, selecione PNG/JPEG/WebP (até 30 MB e 40 megapixels), informe o nome e o projeto e clique em **Importar arte e criar rascunho**. A proporção e a altura da arte são preservadas; não há formato 9:16 obrigatório.
2. Clique em **Desenhar região** e arraste o mouse sobre o fundo. Depois use **Selecionar / mover**: arraste a região para deslocá-la ou o quadrado inferior direito para redimensioná-la. Use zoom, barras de rolagem e **Ver arte inteira** para navegar.
3. Escolha **Tipo antes de desenhar** e **Campo da nova região** antes de arrastar. Tipos: `title`, `subtitle`, `body_text`, `photo`, `caption`, `highlight`, `student_name`. A lista identifica tipo e vínculo. Fotos usam um requisito do projeto, exibido como `P04_F01`, correspondente a `04-1` no catálogo existente. `contain` mostra a foto inteira; `cover` recorta para preencher e permite ajustar o foco horizontal/vertical. A ordem das regiões controla a sobreposição.
4. A composição atualiza automaticamente sobre a arte após as alterações. O modo genérico mantém os marcadores de nome; **Aluno real — somente local** usa o prenome, os textos individuais e exclusivamente fotos aprovadas. A altura textual é automática por padrão, preservando a fonte; use **Altura do texto: Manual** para ajustar livremente ou **Recalcular altura pelo conteúdo** para voltar ao cálculo. Transbordamentos e sobreposições recebem avisos; a página não aumenta automaticamente.
5. Clique em **Salvar template** para persistir uma nova versão. Abra **Abrir um template salvo**, selecione o identificador e clique em **Abrir template** para editar novamente. Salve antes de criar ou abrir outro template. Trocar o aluno atualiza a composição sem gravar dados individuais no template compartilhado. Os contornos técnicos pertencem apenas ao editor; textos têm fundo transparente por padrão. Nenhuma prévia é salva em arquivo pelo aplicativo.

Fundos originais ficam em `assets/backgrounds/`, com nomes por hash e bytes preservados; o editor usa uma cópia visual corrigida por EXIF. Configurações ficam em `data/templates/<id>.json` e revisões imutáveis em `data/templates/versions/`. Com `PORTFOLIO_DATA_DIR` alternativo, os fundos ficam em `<dados>/assets/backgrounds/`. Faça backup dos templates junto com os fundos, além do banco. Artes, templates e capturas locais estão excluídos do Git. Não publique templates que contenham textos pessoais.

O componente JavaScript/SVG local usa a API v2 do Streamlit 1.53 ou superior, sem CDN, npm, serviço externo ou biblioteca adicional de execução. A suíte principal testa modelo, composição e regressões. Para também executar o teste opcional de mouse em Chromium:

```powershell
python -m pip install playwright
python -m playwright install chromium
python -m src.validate
```

Sem Playwright/Chromium, o teste de navegador é marcado como ignorado; isso não valida interação visual. Uma captura sintética da última execução local fica em `outputs/editor-template-sintetico.png`. Não é arte-matriz nem evidência. A validação em navegador foi feita com dados sintéticos e uma imagem branca de teste.

Limites desta etapa: sem PDF, lote, transições automáticas ou prévia contínua de vários módulos; sem rich text ou corte arrastável da própria foto. O enquadramento usa controles de foco em porcentagem. A interface abre a revisão atual; versões anteriores são preservadas para recuperação técnica, sem seletor de histórico. Use armazenamento local com suporte a hard links (como NTFS); pastas de rede/FAT não foram validadas. Em falha de gravação, arquivos temporários e snapshots são preservados, e nova tentativa pode pular um número de versão. Fechar o navegador perde rascunhos não salvos.


### V5.2 premium Experience and safe access migration (DEV-2026-009)

The shared Experience now includes a tactile illustrated portal, locally licensed Fredoka/Nunito/Bree Serif fonts, a replaceable transparent-art registry, independent content/background planes, measurable line-level contrast with glyph outlines, larger environmental motion and project photo navigation/zoom. Publication-only alternatives correct header ordering and reserve actual caption height; saved templates remain untouched. Numerical access is for loopback homologation only; existing long credentials remain available. No public numerical authentication or cloud deployment is claimed. See [engineering mechanisms and limits](docs/V5_2_ENGINEERING.md), [missing art requests](docs/ART_ASSET_REQUESTS.md) and [observed validation](docs/VALIDACAO.md#dev-2026-009).


### V5.3 shared artistic layer (DEV-2026-010)

The Experience now uses 21 transparent object types, three distinct default objects per module, species-specific choreography, content-protected adaptive decoration and a scroll-triggered closing celebration. Studio adds the **Camada artística** tab with animated preview and versioned shared settings. Existing evidence and PDFs remain intact. DDMMAA access is an isolated local pilot with fictitious dates; operational credentials are preserved. See [mechanisms and limits](docs/V5_3_ENGINEERING.md) and [observed validation](docs/VALIDACAO.md#dev-2026-010). Human artistic acceptance and physical-device performance remain separate. No cloud deployment.
