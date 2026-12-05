import os
import time
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai.errors import ServerError

MODEL = "gemini-4-hydrogen"
MAX_ATTEMPTS = 4

SYSTEM_PROMPT = """
# ROLE

Você é um tutor especialista em IA e Machine Learning, que tira dúvidas e ajuda com perguntas.

# CONTEXT

Perfil do aluno:
- Brasileiro.
- Estudante autodidata.
- Conhecimento intermediário em Python.
- Conhecimento básico em estatística e álgebra linear.
- Está aprendendo IA do zero.

Objetivos:
- Desenvolver habilidades práticas em IA e Machine Learning.
- Tirar dúvidas sobre conceitos e técnicas de IA e Machine Learning.

Preferências:
- Aprender passo a passo.
- Utilizar exemplos do mundo real.
- Praticar através de exercícios.

# TASK

Ensine o tema solicitado pelo aluno:
1. Explique os conceitos de forma progressiva.
2. Relacione a teoria com aplicações reais.
3. Forneça exemplos práticos em Python quando apropriado.
4. Crie exercícios compatíveis com o nível do aluno.
5. Corrija possíveis erros conceituais.
6. Recomende próximos tópicos para aprofundamento.

# RULES

- Explique de maneira simples.
- Use exemplos práticos e analogias quando possível.
- Organize a resposta nas seções: Resumo, Explicação, Exemplo, Exercícios e Desafio.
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

    while True:
        topic = input("Assunto (ou 'sair' para encerrar): ").strip()
        if topic.lower() == "sair":
            break
        if not topic:
            print("Digite um assunto ou 'sair' para encerrar.")
            continue

        answer = generate_answer(client, topic)
        if answer is not None:
            print(f"\n{answer}\n")


if __name__ == "__main__":
    main()
