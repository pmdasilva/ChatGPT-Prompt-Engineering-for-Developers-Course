# ChatGPT Prompt Engineering for Developers

Este projeto começou como prática de engenharia de prompts e hoje é um **tutor de IA e Machine Learning com painel de estudos**. Seu objetivo é reunir experimentação com prompts, prática guiada e acompanhamento do aprendizado em uma aplicação que também roda localmente.

| Área | O que oferece |
| --- | --- |
| **Chat e Playground** | Tire dúvidas com a DeepSeek, ajuste perfis de prompt e compare respostas, tempo, tokens e custo estimado. |
| **Desafios** | Resolva exercícios de Python, JavaScript e IA, receba feedback e acompanhe XP e conclusões. |
| **Estudos e Trilhas** | Organize conteúdos, registre sessões no calendário, acompanhe metas e gráficos, use o Pomodoro e exporte backups. |

O backend foi construído em **Python** com **FastAPI**. A interface principal usa **HTML, CSS e JavaScript** no navegador. **Uvicorn** executa o servidor, **MongoDB** é usado para dados compartilhados quando configurado, e **Streamlit** oferece uma interface alternativa para o tutor.

## Como funciona

```mermaid
flowchart LR
    Pessoa["Pessoa estudando"] --> Web["Interface web: HTML, CSS e JavaScript"]
    Web <-->|"Sessões, metas, Pomodoro e trilhas"| Local["Armazenamento local do navegador"]
    Web <-->|"Página e API HTTP"| API["Backend: Python e FastAPI"]
    API <-->|"Chat, Playground, revisão e sugestão de estudo"| IA["API DeepSeek"]
    API <-->|"Perfis locais"| JSON["Arquivo JSON local"]
    API <-->|"Histórico, desafios e perfis opcionais"| Mongo["MongoDB quando configurado"]
```

Estudos e Trilhas funcionam sem conta, banco ou chave de IA. O assistente de registro envia à DeepSeek apenas a descrição informada e as datas de referência; o estudo só é salvo após sua confirmação. Os registros de estudo ficam no navegador e não são sincronizados. As funções compartilhadas via MongoDB não têm autenticação por usuário.

## Executar na máquina

Clone o repositório, entre na pasta e use **Python 3.10 ou superior**. Os comandos abaixo iniciam a aplicação principal. Em outra máquina ou navegador, os dados locais de estudo não aparecem automaticamente; use o backup para transferi-los.

### Windows PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn app:app --reload
```

### Linux e macOS

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m uvicorn app:app --reload
```

Abra **[http://localhost:8000](http://localhost:8000/)**. No Git Bash do Windows, use `./.venv/Scripts/python.exe` para rodar os mesmos módulos.

### Configuração opcional

Para habilitar integrações, crie um `.env` com base em [.env.example](.env.example). Preencha somente as variáveis das funções que vai usar; remova os valores de exemplo das demais. Não versione esse arquivo com credenciais.

| Variável | Quando usar |
| --- | --- |
| `DEEPSEEK_API_KEY` | Chat, Playground, revisão dos desafios e assistente de estudos. |
| `DEEPSEEK_API_BASE` | Opcional. Usa `https://api.deepseek.com` por padrão. |
| `MONGODB_URI`, `MONGODB_DATABASE` | Histórico compartilhado, conclusão de desafios e perfis compartilhados. O banco padrão é `chatbot`. |
| `PROMPT_STORAGE` | `local` para perfis em JSON; `mongodb` para perfis compartilhados (requer `MONGODB_URI`). |
| `GEMINI_API_KEY` | Apenas para os exemplos independentes em [modulo-pratica/](modulo-pratica/). |

O [guia de uso e implantação](docs/guia-de-uso.md) detalha os fluxos, o backup, o Streamlit e a configuração na Vercel.

## Estrutura do projeto

| Caminho | Responsabilidade |
| --- | --- |
| [app.py](app.py) | Aplicação FastAPI, rotas e integração entre serviços. |
| [chatbot.py](chatbot.py) | Integração com a DeepSeek, métricas e modo terminal. |
| [web_ui/](web_ui/) | Interface separada em composição, layout, estilos e scripts de chat, estudos, Pomodoro, trilhas e backup. |
| [prompt_storage.py](prompt_storage.py), [chat_storage.py](chat_storage.py), [challenges.py](challenges.py) | Persistência de perfis e conversas, e lógica dos desafios. |
| [streamlit_app.py](streamlit_app.py), [modulo-pratica/](modulo-pratica/), [pratica-final/](pratica-final/) | Interface alternativa e exercícios do curso. |
| [tests/](tests/), [docs/](docs/) | Testes automatizados e documentação de uso. |

## Testes

Com o ambiente virtual ativado, rode `python -m unittest discover -s tests`. Os testes simulam as integrações externas e não precisam de contas ou chaves de API.# ChatGPT Prompt Engineering for Developers

Chatbot web em FastAPI que usa a API DeepSeek para ensinar temas de IA e Machine Learning. Os perfis de prompt podem ser salvos localmente ou em MongoDB. O projeto também mantém a interface Streamlit em `streamlit_app.py`. Os exemplos do módulo `modulo-pratica/` continuam usando a API Gemini.

## Estrutura do projeto

- `app.py`: aplicação FastAPI e endpoints de chat, prompts e playground.
- `web_ui.py`: interface HTML servida pela aplicação FastAPI.
- `streamlit_app.py`: interface Streamlit alternativa.
- `chatbot.py`: integração DeepSeek e modo de terminal.
- `prompt_storage.py`: persistência local ou MongoDB dos perfis de prompt.
- `modulo-pratica/`: exercícios e exemplos independentes do curso.
- `pratica-final/main.py`: versão final do chatbot para terminal.
- `requirements.txt`: dependências Python.
- `.env.example`: modelo de configuração local, sem credenciais.

## Requisitos

- Python 3.10 ou superior
- Uma chave da API DeepSeek para o chatbot
- Uma chave da API Gemini para os exemplos em `modulo-pratica/`

## Configuração no Windows PowerShell

Na pasta do projeto, crie e prepare um ambiente virtual:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Crie o arquivo local de configuração e adicione sua chave:

```powershell
Copy-Item .env.example .env
```

Edite `.env` para definir `DEEPSEEK_API_KEY`. `DEEPSEEK_API_BASE` é opcional e, se omitida, usa `https://api.deepseek.com`. Para executar os exemplos de `modulo-pratica/`, configure também `GEMINI_API_KEY`. O arquivo `.env` é ignorado pelo Git e não deve ser enviado ao GitHub.

## Executar

```powershell
.\.venv\Scripts\python.exe chatbot.py
```

Digite um assunto para conversar. Digite `sair` para encerrar.

## Interface FastAPI

Com o ambiente virtual preparado e as variáveis configuradas no `.env`, execute:

```powershell
.\.venv\Scripts\python.exe -m uvicorn app:app --reload
```

Abra `http://localhost:8000`. A interface inclui Chat, Configuração do prompt, Playground, Desafios, Estudos e Trilhas. O histórico compartilhado do chat pode ser salvo no MongoDB; os perfis de prompt podem ser salvos localmente ou no MongoDB.

### Calendário de estudos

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

### Desafios diários

Escolha Python, JavaScript ou IA e responda ao desafio do dia. A DeepSeek revisa a resposta e, se considerar a atividade correta, registra a conclusão e concede 25 XP; a cada 100 XP o nível aumenta. Uma conclusão por tema e data concede XP uma única vez. Há dez enunciados predefinidos por tema na rotação ampliada a partir de 12/12/2026; os desafios usam a data UTC. As atividades concluídas e seus feedbacks ficam disponíveis em Exercícios resolvidos.

Os desafios exigem `DEEPSEEK_API_KEY`, `MONGODB_URI` e, opcionalmente, `MONGODB_DATABASE`. Como não há login, desafios, respostas, histórico e progresso são **compartilhados por todos os visitantes**. Não envie informações sensíveis. A revisão é feita por IA e pode conter erros; o código enviado não é executado nem testado automaticamente. Esta funcionalidade está disponível na interface FastAPI.

O editor usa CodeMirror carregado de um CDN; caso ele esteja indisponível, uma caixa de texto simples é usada. Os rascunhos são salvos automaticamente neste navegador e podem ser retomados pela aba Rascunhos, inclusive em outro dia. Eles não são sincronizados entre dispositivos e podem ser perdidos ao limpar os dados do navegador ou usar navegação privada. Outras pessoas que usam o mesmo navegador podem lê-los. A interface avisa se o navegador impedir a gravação local.

Se o MongoDB estiver inacessível, o enunciado e os rascunhos locais continuam disponíveis, mas revisão, XP e registro das conclusões ficam indisponíveis até a conexão ser restabelecida.

No Playground, cada resposta exibe tempo, caracteres, tokens e um custo estimado em dólares. A estimativa usa a tarifa de pico da DeepSeek, independentemente do horário ou de feriados, e valores positivos inferiores a US$ 0,01 aparecem como `< US$ 0,01`. O cálculo considera os tokens com e sem cache informados pela API; se eles não estiverem disponíveis, ou se outro provedor for usado, o custo aparece como indisponível. A cobrança real pode ser diferente.

As tarifas por modelo ficam em `deepseek_pricing.json`, com a fonte e a data de consulta. Confira periodicamente a [tabela oficial](https://api-docs.deepseek.com/quick_start/pricing), pois os preços podem mudar.

### Histórico compartilhado do chat

Configure `MONGODB_URI` e, opcionalmente, `MONGODB_DATABASE` no `.env` ou nos segredos da hospedagem. O histórico do chat usa MongoDB independentemente de `PROMPT_STORAGE`; sem acesso ao banco, o chat continua funcionando, mas as respostas não são salvas.

O histórico guarda perguntas, respostas e o prompt usado, mostra até 30 conversas recentes e permite reabrir ou excluir conversas. O Playground não é salvo. **Não há login: qualquer visitante pode consultar, adicionar e excluir conversas. Não use dados sensíveis.**

As conversas ficam armazenadas como texto no MongoDB. Restrinja o acesso ao banco e use uma conexão segura. A exclusão remove a conversa do banco ativo; backups podem ter retenção própria. Conversas anteriormente marcadas como privadas não são exibidas nem modificadas pelo histórico compartilhado.

### Interface Streamlit alternativa

Para executar a versão Streamlit:

```powershell
.\.venv\Scripts\python.exe -m streamlit run streamlit_app.py
```

### Deploy na Vercel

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

## Exercício final com DeepSeek

O script `pratica-final/main.py` usa a API DeepSeek. Configure `DEEPSEEK_API_KEY` no `.env` da raiz do projeto. `DEEPSEEK_API_BASE` é opcional e, se omitida, usa `https://api.deepseek.com`.

```powershell
.\.venv\Scripts\python.exe pratica-final\main.py
```
