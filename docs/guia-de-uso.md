# Guia de uso e implantação

Para instalar as dependências, iniciar o FastAPI e entender a arquitetura, siga o [início rápido](../README.md#executar-na-máquina). Este guia detalha as funções da interface principal e as opções alternativas de execução e implantação.

## Estudos e Trilhas

### Agenda e progresso

Na aba **Estudos**, registre o nome e o tipo de conteúdo, a data e hora de início e a data e hora de fim. O calendário destaca os dias com registro; selecione um dia para ver os conteúdos estudados. O painel mostra o tempo total, os dias distintos estudados e a quantidade de conteúdos no mês selecionado, com gráficos de tempo por semana e por conteúdo. Sessões que passam da meia-noite são divididas entre os dias, e horários sobrepostos não são aceitos para evitar contagem duplicada.

A aba **Estudos** abre na **Agenda**, com o calendário, as sessões do dia, o Pomodoro e os formulários de registro. O calendário mostra o tempo de estudo de cada dia com registro; use **Hoje** para voltar à data atual. Em **Progresso** ficam as metas, os gráficos e o planejamento do mês.

Selecione um dia no calendário para ver, logo abaixo, todas as sessões em ordem de horário, a quantidade de sessões e o tempo total. Use **Adicionar estudo neste dia** para iniciar outro registro na data selecionada. Também é possível editar ou excluir cada sessão. As alterações afetam a sessão completa, inclusive se ela aparecer em mais de um dia. A exclusão pede confirmação.

A lista **Planejado nas trilhas** mostra os inícios de trilha e os conteúdos agendados no mês. O calendário sinaliza essas datas com uma borda tracejada e um ponto. Selecione o dia para ver o planejamento; o botão **Registrar estudo** de um conteúdo preenche o nome, a data e a trilha no formulário. Somente sessões salvas contam para horas e metas. Alterar ou excluir um plano não muda os estudos já registrados.

No **Assistente de registro**, descreva uma sessão em texto livre e use **Preencher com IA**. A descrição e as datas de referência são enviadas à DeepSeek; não inclua dados sensíveis. Confira e complete os campos sugeridos antes de salvar. O assistente não grava o estudo automaticamente, e o formulário manual continua disponível sem a chave da API.

Em **Configurar metas**, informe quantas horas pretende estudar por dia, semana e mês. Digite um valor fracionário, como 1,5 h para 1 h 30 min, ou deixe o campo em branco (ou com `0`) para remover a meta. Valores fracionários são arredondados para o minuto mais próximo ao salvar. O progresso acompanha o dia selecionado; a semana vai de segunda a domingo, inclusive quando atravessa meses. Na rosca **Tempo por conteúdo**, todas as sessões do mesmo tópico no mês exibido são somadas em uma única fatia, mesmo que o tipo, os acentos, as maiúsculas ou os espaços variem.

O **Pomodoro** começa com 25 minutos de foco e 5 de descanso. Ajuste cada duração de 1 a 180 minutos com o relógio parado. Ao terminar uma etapa, o Pomodoro exibe um aviso, toca um sinal e aguarda você iniciar a próxima etapa. Use **Testar som** para conferir o áudio; alguns navegadores exigem uma interação após recarregar a página. As durações e o estado do relógio são mantidos neste navegador. Ao concluir o foco, **Registrar foco concluído** preenche o formulário com os intervalos efetivos, sem contar pausas ou descanso. Escolha o conteúdo e salve para adicionar a sessão ao calendário. Nada é salvo como estudo automaticamente.

Os registros ficam no armazenamento local do navegador, sem precisar de DeepSeek ou MongoDB. Eles não são sincronizados entre dispositivos ou navegadores e podem ser perdidos ao limpar os dados do site.

Em **Backup de estudos**, use **Exportar backup** para baixar um JSON com sessões, trilhas, metas e preferências do Pomodoro. O arquivo não inclui o ciclo em andamento nem o foco que ainda não foi salvo como estudo. Ao escolher um arquivo para importar, confira a prévia e confirme. Duplicatas e conflitos são ignorados, e as metas e preferências locais existentes são mantidas. Guarde o arquivo em local privado: ele contém o histórico de estudo em texto legível.

### Trilhas de estudo

Na aba **Trilhas**, use **Nova trilha** para informar o nome, a data de início, quantos dias corridos pretende dedicar a ela e, opcionalmente, o total de horas planejadas. O dia de início conta como o primeiro dia. Selecione uma trilha na lista para abrir os detalhes e a linha do tempo de conteúdos. Em **Adicionar conteúdo**, cadastre subtarefas com datas próprias. Você pode editar, excluir e concluir cada item. Use **Finalizar** para mover a trilha para **Finalizadas** ou **Reabrir** para movê-la de volta. O planejamento é local ao navegador e aparece automaticamente na aba Estudos.

O tempo de estudo registrado da trilha soma as sessões vinculadas e aparece no detalhe e na lista **Finalizadas**, separado das horas planejadas. Cada conteúdo também mostra seu próprio total registrado, separado da marcação de conclusão. Ao registrar a partir de um item planejado no calendário, a trilha e o conteúdo já vêm selecionados. Para incluir uma sessão antiga, edite o registro em **Estudos** e escolha a trilha e, opcionalmente, o conteúdo. Sessões sem vínculo não são atribuídas pelo nome.

## Desafios diários

Escolha Python, JavaScript ou IA e responda ao desafio do dia. A DeepSeek revisa a resposta e, se considerar a atividade correta, registra a conclusão e concede 25 XP; a cada 100 XP o nível aumenta. Uma conclusão por tema e data concede XP uma única vez. Há dez enunciados predefinidos por tema na rotação ampliada a partir de 12/12/2026; os desafios usam a data UTC. As atividades concluídas e seus feedbacks ficam disponíveis em Exercícios resolvidos.

Os desafios exigem `DEEPSEEK_API_KEY`, `MONGODB_URI` e, opcionalmente, `MONGODB_DATABASE`. Como não há login, desafios, respostas, histórico e progresso são **compartilhados por todos os visitantes**. Não envie informações sensíveis. A revisão é feita por IA e pode conter erros; o código enviado não é executado nem testado automaticamente. Esta funcionalidade está disponível na interface FastAPI.

O editor usa CodeMirror carregado de um CDN; caso ele esteja indisponível, uma caixa de texto simples é usada. Os rascunhos são salvos automaticamente neste navegador e podem ser retomados pela aba Rascunhos, inclusive em outro dia. Eles não são sincronizados entre dispositivos e podem ser perdidos ao limpar os dados do navegador ou usar navegação privada. Outras pessoas que usam o mesmo navegador podem lê-los. A interface avisa se o navegador impedir a gravação local.

Se o MongoDB estiver inacessível, o enunciado e os rascunhos locais continuam disponíveis, mas revisão, XP e registro das conclusões ficam indisponíveis até a conexão ser restabelecida.

## Chat, prompts e Playground

Em **Configuração do prompt**, defina o modelo, o estilo das respostas e os parâmetros de geração. No **Playground**, experimente os perfis sem salvar as respostas no histórico do chat.

Cada resposta do Playground exibe tempo, caracteres, tokens e um custo estimado em dólares. A estimativa usa a tarifa de pico da DeepSeek, independentemente do horário ou de feriados, e valores positivos inferiores a US$ 0,01 aparecem como `< US$ 0,01`. O cálculo considera os tokens com e sem cache informados pela API; se eles não estiverem disponíveis, ou se outro provedor for usado, o custo aparece como indisponível. A cobrança real pode ser diferente.

As tarifas por modelo ficam em [deepseek_pricing.json](../deepseek_pricing.json), com a fonte e a data de consulta. Confira periodicamente a [tabela oficial](https://api-docs.deepseek.com/quick_start/pricing), pois os preços podem mudar.

### Histórico compartilhado do chat

Configure `MONGODB_URI` e, opcionalmente, `MONGODB_DATABASE` no `.env` ou nos segredos da hospedagem. O histórico do chat usa MongoDB independentemente de `PROMPT_STORAGE`; sem acesso ao banco, o chat continua funcionando, mas as respostas não são salvas.

O histórico guarda perguntas, respostas e o prompt usado, mostra até 30 conversas recentes e permite reabrir ou excluir conversas. O Playground não é salvo. **Não há login: qualquer visitante pode consultar, adicionar e excluir conversas. Não use dados sensíveis.**

As conversas ficam armazenadas como texto no MongoDB. Restrinja o acesso ao banco e use uma conexão segura. A exclusão remove a conversa do banco ativo; backups podem ter retenção própria. Conversas anteriormente marcadas como privadas não são exibidas nem modificadas pelo histórico compartilhado.

## Outras formas de executar

Os comandos abaixo pressupõem o ambiente virtual ativado e `DEEPSEEK_API_KEY` configurada no `.env`.

### Tutor no terminal

```bash
python chatbot.py
```

Digite um assunto para conversar e `sair` para encerrar.

### Interface Streamlit

Para executar a versão Streamlit:

```bash
python -m streamlit run streamlit_app.py
```

## Implantação na Vercel

O arquivo raiz `app.py` exporta a aplicação FastAPI como `app`, que é o entrypoint Python esperado pela Vercel. O deploy pode usar a detecção automática do framework; não configure um comando de inicialização Streamlit nem defina `PORT`.

Configure estas variáveis no painel da Vercel:

```text
DEEPSEEK_API_KEY=<sua-chave-da-DeepSeek>
PROMPT_STORAGE=mongodb
MONGODB_URI=<uri-de-conexao-publicamente-acessivel>
MONGODB_DATABASE=chatbot
```

`DEEPSEEK_API_BASE` é opcional e usa `https://api.deepseek.com` por padrão. O `.env` local não é enviado ao Git; configure os valores como variáveis de ambiente da Vercel.

### Persistência de prompts no MongoDB

Para manter os prompts disponíveis após reinicializações e compartilhá-los entre instâncias do app:

1. Crie um banco/usuário MongoDB com acesso `readWrite` ao banco usado pela aplicação.
2. Configure as variáveis de ambiente no serviço de hospedagem (ou no `.env` local):

```text
PROMPT_STORAGE=mongodb
MONGODB_URI=mongodb+srv://<usuario>:<senha>@<cluster>/
MONGODB_DATABASE=chatbot
```

`MONGODB_DATABASE` é opcional e usa `chatbot` por padrão. Nunca envie a URI real ao GitHub; configure-a como segredo no provedor de hospedagem. A URI precisa ser acessível a partir da Vercel. Endereços internos como `*.railway.internal` não são acessíveis fora da rede privada do Railway; use uma URI pública do provedor ou MongoDB Atlas.

Os prompts salvos no MongoDB são compartilhados: qualquer visitante pode consultá-los, criar novos e editar os existentes. Sem autenticação, não há controle de acesso por usuário. Para desenvolvimento sem MongoDB, mantenha `PROMPT_STORAGE=local`.

### Exercício final com DeepSeek

O script `pratica-final/main.py` usa a API DeepSeek. Configure `DEEPSEEK_API_KEY` no `.env` da raiz do projeto. `DEEPSEEK_API_BASE` é opcional e, se omitida, usa `https://api.deepseek.com`.

```bash
python pratica-final/main.py
```
