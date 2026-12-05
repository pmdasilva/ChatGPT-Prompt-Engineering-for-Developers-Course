# ChatGPT Prompt Engineering for Developers

Chatbot de terminal que usa a API Gemini para ensinar temas de IA e Machine Learning.

O notebook foi mantido como referência. Para executar o projeto como um programa Python, use `chatbot.py`.

## Requisitos

- Python 3.10 ou superior
- Uma chave da API Gemini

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

Edite `.env` para definir `GEMINI_API_KEY`. Esse arquivo é ignorado pelo Git e não deve ser enviado ao GitHub.

## Executar

```powershell
.\.venv\Scripts\python.exe chatbot.py
```

Digite um assunto para conversar. Digite `sair` para encerrar.
