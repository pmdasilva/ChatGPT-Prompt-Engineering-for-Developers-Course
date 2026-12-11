# ChatGPT Prompt Engineering for Developers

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

Abra `http://localhost:8000`. A interface inclui Chat, Configuração do prompt, Playground e Desafios. O histórico compartilhado do chat pode ser salvo no MongoDB; os perfis de prompt podem ser salvos localmente ou no MongoDB.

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
