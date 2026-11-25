# Editor semântico de templates

Inicie pelo INICIAR_PORTFOLIOS.bat e abra Editor de Templates. Se o programa já estava aberto durante uma atualização, salve os rascunhos, encerre com Ctrl+C e inicie novamente.

## Projeto 4

Na própria tela do editor, **Projeto desta tela** mostra o bloco atual. Para trocar, selecione outro e clique em **Aplicar projeto**: os vínculos equivalentes e requisitos das fotos são atualizados no rascunho, mantendo posições, estilos e textos livres. A troca é recusada se o novo bloco não possui um campo já utilizado. O arquivo salvo só muda ao clicar em **Salvar template**.

O painel **Textos disponíveis neste projeto** apresenta apenas os textos do bloco selecionado, separados em **Apresentação do projeto**, **Chamada e destaques** e **Legendas das fotos**. Para preencher uma região existente, escolha-a em **Região para receber o texto**, escolha o conteúdo em **Texto do projeto**, confira a prévia textual e clique em **Aplicar texto à região selecionada**. A opção **Chamada da criança** corresponde ao campo `individual_call` e pode ser aplicada a qualquer região de texto, inclusive uma região desenhada como subtítulo. Depois clique em **Atualizar prévia** e **Salvar template**. O tipo, posição e estilo da região são preservados; a escolha explícita substitui seu vínculo textual. Fotos são configuradas em Requisito pedagógico.

Para um template que já tem fotos, clique em **Preencher textos do projeto** na barra do editor. O rascunho recebe o título e a introdução disponíveis na referência e as legendas correspondentes às fotos desenhadas. Campos literais vazios são vinculados automaticamente; textos preenchidos, vínculos, fotos e estilos existentes são preservados. A operação pode ser repetida sem duplicar os vínculos. As legendas ficam abaixo da foto quando há espaço; caso contrário, são posicionadas em outra área livre. Sem espaço, o editor avisa para ajustar as regiões e tentar novamente. Confira a prévia e clique em **Salvar template**. A instrução fotográfica do original não é incluída como legenda. As edições globais e individuais continuam valendo.

1. Em Criar template a partir de uma arte, escolha o Projeto 4 e envie a arte local `P04_HORTA_BG_V01.png`. Os bytes originais serão preservados.
2. Selecione `title` em Tipo antes de desenhar. Em Campo da nova região, escolha `P04.title` e arraste o retângulo sobre a arte.
3. O painel Conteúdo associado mostra o texto da professora automaticamente. A lista e o rótulo da região mostram `title — P04.title`.
4. Crie `body_text` com `P04.introduction`; duas regiões `photo`, uma para `P04_F01` e outra para `P04_F02`; e regiões `caption` com `P04.caption_1` e `P04.caption_2`.
5. Ajuste posição, tamanho, enquadramento, família, tamanho da fonte, peso, cor, alinhamento, altura de linha, espaçamento entre letras, margem interna e quebra automática. Os valores tipográficos usam referência de 1080 pixels de largura e acompanham a redução da prévia.
6. Confira a composição automática sobre a arte. Fotos sintéticas e evidências aprovadas ausentes têm marcadores explícitos e não geram evidências. Textos ausentes também são sinalizados. A altura textual é calculada preservando fonte, posição e largura. Arrastar a alça ou editar Altura ativa o modo manual; Recalcular altura pelo conteúdo reativa o cálculo automático. Texto que excede a altura manual ou os limites da arte recebe contorno vermelho e aviso. Sobreposição de regiões é permitida, com tracejado âmbar informativo. Contornos e avisos ficam somente no editor, sem integrar a composição.
7. Salve o template. Depois de reiniciar, use Abrir um template salvo para recuperar regiões, vínculos e estilos.

`subtitle`, `highlight` e `student_name` seguem o mesmo fluxo. Abertura geral, síntese e encerramento também aparecem entre as seções disponíveis. A abertura geral não possui requisitos fotográficos. Trocar o tipo preserva o estilo e guarda a origem anterior para recuperá-la ao voltar ao tipo anterior. Confira o vínculo após a troca; Aplicar estilo sugerido é uma ação explícita.

## Conteúdo e personalizações

O TXT de referência é lido localmente e permanece intacto. O catálogo gerado fica em `config/conteudo_pedagogico_2026.json`, com esquema 1, hash e linhas de origem. Contém 13 seções, com instruções editoriais separadas dos campos destinados à composição. As descrições fotográficas não são oferecidas como legendas. Campos ausentes são informados, nunca completados automaticamente.

O catálogo e suas versões são privados e excluídos do Git, pois podem conter assinatura e outros textos pessoais. Com PORTFOLIO_DATA_DIR alternativo, ficam no subdiretório config dessa pasta. Preserve o TXT, o catálogo e `config/pedagogy_versions` na cópia de segurança local. O catálogo existente não é reimportado automaticamente: use Reimportar referência local preservando edições após revisar uma alteração no TXT. O importador espera a estrutura atual da referência; mudanças de formato exigem revisão técnica.

Em Textos pedagógicos — original, edição global e personalização:

- Confira o original e as linhas de origem. Escolha o campo e o alcance Global ou Individual. Para Individual, selecione antes o aluno em Aluno real na prévia.
- Salvar edição de texto mantém uma revisão no SQLite. A prioridade é **individual > global > original**. Mudanças globais preservam personalizações existentes.
- Restaurar texto original neste alcance remove a edição global; no alcance individual, grava uma cópia do original, que prevalece sobre futuras mudanças globais. Remover personalização e seguir texto global/original volta a seguir a precedência normal.
- Revisão para recuperar permite inspecionar e recuperar uma versão anterior. Recuperar também cria uma nova revisão, sem apagar histórico.

Marcadores de nome declarados pelo catálogo são preservados nos originais. Na prévia de aluno real, tokens isolados reconhecidos recebem o primeiro nome cadastrado; a prévia genérica mantém os marcadores e informa que não está personalizada. Identificadores com sublinhados, trechos literais e tokens não declarados não são substituídos. Isso não gera observações sobre a criança. Texto informado é um conteúdo local do próprio template; campos pedagógicos usam as edições persistidas com a precedência acima. O seletor de aluno atualiza textos e composição sem salvar dados pessoais no template compartilhado.

## Compatibilidade e limites

Templates de esquema 1 continuam legíveis; o próximo salvamento usa esquema 2, mantendo campos desconhecidos e revisões anteriores. A proporção e a altura da arte continuam livres; coordenadas permanecem normalizadas. Não há ampliação automática do fundo nem fixação em 1920 pixels: aumente as regiões nos limites da arte ou importe outra arte para um novo template.

As fontes oferecidas são as disponíveis no sistema: Arial, Segoe UI e Georgia no Windows verificado. São usadas da instalação local, sem redistribuição. Em Arial e Georgia, seminegrito usa a variante negrito disponível; Segoe UI tem variante seminegrito própria. Não há upload de fontes ou rich text. Alterar fontes do sistema pode afetar a composição. A revisão de legibilidade pela professora, especialmente na largura de um smartphone, continua necessária.

Fechar o navegador perde rascunhos não salvos. Salve o template e as edições de texto em seus respectivos botões. A composição atualiza automaticamente após editar regiões e salvar edições pedagógicas; Atualizar prévia continua disponível para solicitar uma atualização explícita. Sem PDF definitivo, lote ou portal nesta etapa.

## Atualização automática — DEV-2026-005

As orientações anteriores que pediam Atualizar prévia após cada edição foram substituídas pela composição automática. Mudanças próximas são agrupadas com espera de 220 ms após a última entrada; a rasterização depende do servidor local. Durante movimento/redimensionamento, a camada acompanha o gesto e depois recebe a composição recalculada. O zoom e a seleção são preservados durante as reexecuções normais.

Textos têm fundo transparente por padrão. Em Fundo da região, escolha Cor sólida somente se desejar um fundo efetivo. O contorno verde de seleção não representa esse fundo. As camadas do editor e a composição usam a mesma medição e rasterização em 1080 px; o zoom apenas escala essa representação. Não há redução automática de fonte nem expansão da página. Ajuste regiões que recebam aviso de transbordamento antes de usar a composição. Fontes do sistema sem determinado símbolo podem exibir um glifo ausente; a revisão de legibilidade continua necessária.
