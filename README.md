# ChatGPT Prompt Engineering for Developers

Chatbot com interface web que usa a API DeepSeek para ensinar temas de IA e Machine Learning. Os perfis de prompt podem ser salvos localmente ou em MongoDB Atlas. Os exemplos do módulo `modulo-pratica/` continuam usando a API Gemini.

## Estrutura do projeto

- `app.py`: interface web com chat, configuração de prompts e playground.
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

## Interface web

Com o ambiente virtual preparado e a chave configurada no `.env`, execute:

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```

O navegador abrirá a interface de chat. O histórico é mantido durante a sessão e as últimas mensagens são usadas como contexto para as respostas. A aba **Configuração do prompt** permite criar e editar perfis; por padrão, eles ficam em `prompt_profiles.json`, um arquivo local ignorado pelo Git. Na aba **Playground**, selecione um prompt e teste uma mensagem sem usar o histórico do chat.

### Persistência de prompts no MongoDB Atlas

Para manter os prompts disponíveis após reinicializações e compartilhá-los entre instâncias do app:

1. Crie um cluster e um usuário de banco no MongoDB Atlas, concedendo acesso `readWrite` ao banco usado pela aplicação.
2. Configure as variáveis de ambiente no serviço de hospedagem (ou no `.env` local):

```text
PROMPT_STORAGE=mongodb
MONGODB_URI=mongodb+srv://<usuario>:<senha>@<cluster>/
MONGODB_DATABASE=chatbot
```

`MONGODB_DATABASE` é opcional e usa `chatbot` por padrão. Nunca envie a URI real ao GitHub; configure-a como segredo no provedor de hospedagem. O Atlas também precisa permitir conexões de rede do ambiente onde o app está executando.

Os prompts salvos no MongoDB são compartilhados: qualquer visitante pode consultá-los, criar novos e editar os existentes. Sem autenticação, não há controle de acesso por usuário. Para desenvolvimento sem MongoDB, mantenha `PROMPT_STORAGE=local`.

## Exercício final com DeepSeek

O script `pratica-final/main.py` usa a API DeepSeek. Configure `DEEPSEEK_API_KEY` no `.env` da raiz do projeto. `DEEPSEEK_API_BASE` é opcional e, se omitida, usa `https://api.deepseek.com`.

```powershell
.\.venv\Scripts\python.exe pratica-final\main.py
```
