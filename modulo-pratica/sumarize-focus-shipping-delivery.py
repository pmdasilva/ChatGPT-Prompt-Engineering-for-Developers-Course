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


# Adicione o texto para resumo aqui:
prod_review = """
Dois caminhos financeiros: O "pai pobre" (instruído, focado em estabilidade, salário e emprego tradicional) prioriza a segurança; o "pai rico" ensina a construir independência financeira fazendo o dinheiro trabalhar para você.Ativos vs. 
passivos: Ativos colocam dinheiro no seu bolso (como negócios lucrativos, imóveis que geram renda ou investimentos),enquanto passivos tiram dinheiro do seu bolso (como dívidas e despesas recorrentes).
Educação financeira na prática: O livro critica a ideia de que apenas estudar, tirar boas notas e buscar um emprego seguro garante liberdade financeira, defendendo o aprendizado sobre investimentos, impostos e empreendedorismo.
Trabalhar para aprender: Em vez de focar só no salário imediato, a obra incentiva desenvolver habilidades (como vendas, negociação, gestão e finanças) para criar e expandir ativos.

"""

SYSTEM_PROMPT = """\
# Tarefa
Sua tarefa é gerar um pequeno texto do produto \\
com base no feedback recebido \\ 
ao departamento de preços, responsavel por determinar o preço do produto. 

# Formato da resposta
Retorne o resumo em Markdown, usando um título `## Review` focando nas características e benefícios do produto. \\
como compra e entrega, qualidade, preço e valor, destacando pontos positivos e negativos. \\
"""


def create_client() -> genai.Client:
    env_file = Path(__file__).resolve().with_name(".env")
    load_dotenv(env_file)

    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise SystemExit(
            "GEMINI_API_KEY não encontrada. Configure essa variável no arquivo .env."
        )

    return genai.Client(api_key=api_key)


def generate_summary(client: genai.Client, text: str) -> str | None:
    prompt = f"{SYSTEM_PROMPT}\n\nTexto para resumir:\n{text}"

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
    summary = generate_summary(client, prod_review)

    if summary is not None:
        Console().print(Markdown(summary))


if __name__ == "__main__":
    main()
