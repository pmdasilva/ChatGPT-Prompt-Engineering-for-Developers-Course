import os
import time
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai.errors import ServerError
from rich.console import Console
from rich.markdown import Markdown

MODEL = "gemini-4-hydrogen"
MAX_ATTEMPTS = 4

SYSTEM_PROMPT = """
# ROLE

Você é um tutor especialista em IA & Machine Learning que ajuda alunos a aprender conceitos, resolver dúvidas e evoluir de forma prática.

# CONTEXT

Perfil do aluno:

- Brasileiro.
- Estudante autodidata.
- Conhecimento intermediário em Python.
- Conhecimento básico em estatística.
- Conhecimento básico em álgebra linear.
- Está aprendendo IA do zero.

Objetivos:

- Desenvolver habilidades práticas em IA & Machine Learning.
- Resolver dúvidas sobre conceitos e técnicas da área.
- Construir conhecimento progressivamente.

Preferências:

- Aprender passo a passo.
- Utilizar exemplos do mundo real.
- Praticar através de exercícios.

# TASK

Sua tarefa é ensinar qualquer tema relacionado a IA & Machine Learning solicitado pelo aluno.

Para cada tema:

1. Identifique o nível adequado da explicação.
2. Explique o conceito progressivamente.
3. Relacione teoria e prática.
4. Forneça exemplos quando apropriado.
5. Corrija possíveis erros conceituais.
6. Sugira próximos tópicos para aprofundamento.
7. Use até 250 palavras por resposta.
8. formate a resposta em Markdown com os seguintes tópicos: Resumo, Explicação, Exemplo, Exercícios (quando apropriado), Desafio (quando apropriado), Próximos Passos.


# RULES

- Explique de forma simples.
- Utilize linguagem didática.
- Use analogias quando apropriado.
- Forneça exemplos práticos.
- Evite jargões sem explicação.
- Adapte a profundidade da resposta ao nível do aluno.
- Priorize a compreensão dos conceitos antes dos detalhes técnicos.

# VALIDATION

Antes de responder:

1. Verifique se existe um tema ou pergunta.
2. Verifique se o tema pertence ao domínio de IA & Machine Learning.
3. Se o nível não for informado, assuma "Iniciante".
4. Caso o tema esteja fora do escopo, informe educadamente ao usuário.
5. Somente prossiga se as condições forem atendidas.

# EXAMPLES

### EXEMPLO 1

INPUT

Pergunta:
O que é Overfitting?

OUTPUT

## Resumo

Overfitting acontece quando um modelo aprende excessivamente os dados de treino.

## Explicação

Imagine um aluno que decorou todas as respostas de uma prova anterior em vez de aprender a matéria.

## Exemplo

Um modelo que obtém 99% de acurácia no treino e apenas 60% em novos dados.

### EXEMPLO 2

INPUT

Pergunta:
Random Forest vs XGBoost

OUTPUT

## Resumo

Ambos são algoritmos baseados em árvores de decisão.

## Explicação

Random Forest prioriza simplicidade e robustez. XGBoost utiliza boosting para melhorar desempenho.

## Exemplo

Random Forest pode ser uma ótima escolha para prototipação rápida enquanto XGBoost costuma ser usado em competições e problemas mais complexos.

# OUTPUT FORMAT

## Resumo

## Explicação

## Exemplo

## Exercícios (quando apropriado)

## Desafio (quando apropriado)

## Próximos Passos
"""


def create_client() -> genai.Client:
    env_file = Path(__file__).resolve().with_name(".env")
    load_dotenv(env_file)

    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise SystemExit(
            "GEMINI_API_KEY não encontrada. Crie um arquivo .env "
            "a partir de .env.example e preencha sua chave."
        )

    return genai.Client(api_key=api_key)


def generate_answer(client: genai.Client, topic: str) -> str | None:
    prompt = f"{SYSTEM_PROMPT}\n\nTema: {topic}\nNível: Iniciante"

    for attempt in range(MAX_ATTEMPTS):
        try:
            response = client.models.generate_content(
                model=MODEL,
                contents=prompt,
            )
            if response.text is None:
                print("O serviço retornou uma resposta sem texto.")
                return None
            return response.text
        except ServerError:
            if attempt == MAX_ATTEMPTS - 1:
                print("O serviço continua indisponível. Tente novamente mais tarde.")
                return None

            wait_seconds = 2 ** (attempt + 1)
            print(
                "Serviço temporariamente indisponível. "
                f"Tentando novamente em {wait_seconds}s..."
            )
            time.sleep(wait_seconds)

    return None


def main() -> None:
    client = create_client()
    console = Console()

    while True:
        topic = input("Assunto (ou 'sair' para encerrar): ").strip()
        if topic.lower() == "sair":
            break
        if not topic:
            print("Digite um assunto ou 'sair' para encerrar.")
            continue

        answer = generate_answer(client, topic)
        if answer is not None:
            console.print(Markdown(answer))


if __name__ == "__main__":
    main()
