import os
import time
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai.errors import ServerError
from rich.console import Console
from rich.markdown import Markdown

from chatbot import SYSTEM_PROMPT

MODEL = "gemini-4-hydrogen"
MAX_ATTEMPTS = 4


# Adicione o texto para resumo aqui:
prod_review = """
Dois caminhos financeiros: O "pai pobre" (instruído, focado em estabilidade, salário e emprego tradicional) prioriza a segurança; o "pai rico" ensina a construir independência financeira fazendo o dinheiro trabalhar para você.Ativos vs. 
passivos: Ativos colocam dinheiro no seu bolso (como negócios lucrativos, imóveis que geram renda ou investimentos),enquanto passivos tiram dinheiro do seu bolso (como dívidas e despesas recorrentes).
Educação financeira na prática: O livro critica a ideia de que apenas estudar, tirar boas notas e buscar um emprego seguro garante liberdade financeira, defendendo o aprendizado sobre investimentos, impostos e empreendedorismo.
Trabalhar para aprender: Em vez de focar só no salário imediato, a obra incentiva desenvolver habilidades (como vendas, negociação, gestão e finanças) para criar e expandir ativos.

"""


review_1 = prod_review 

# review for a standing lamp
review_2 = """
Needed a nice lamp for my bedroom, and this one \\
had additional storage and not too high of a price \\
point. Got it fast - arrived in 2 days. The string \\
to the lamp broke during the transit and the company \\
happily sent over a new one. Came within a few days \\
as well. It was easy to put together. Then I had a \\
missing part, so I contacted their support and they \\
very quickly got me the missing piece! Seems to me \\
to be a great company that cares about their customers \\
and products. 
"""

# review for an electric toothbrush
review_3 = """
My dental hygienist recommended an electric toothbrush, \\
which is why I got this. The battery life seems to be \\
pretty impressive so far. After initial charging and \\
leaving the charger plugged in for the first week to \\
condition the battery, I've unplugged the charger and \\
been using it for twice daily brushing for the last \\
3 weeks all on the same charge. But the toothbrush head \\
is too small. I’ve seen baby toothbrushes bigger than \\
this one. I wish the head was bigger with different \\\
length bristles to get between teeth better because \\
this one doesn’t.  Overall if you can get this one \\
around the $50 mark, it's a good deal. The manufactuer's \\
replacements heads are pretty expensive, but you can \\
get generic ones that're more reasonably priced. This \\
toothbrush makes me feel like I've been to the dentist \\
every day. My teeth feel sparkly clean! 
"""

# review for a blender
review_4 = """
So, they still had the 17 piece system on seasonal \\
sale for around $49 in the month of November, about \\
half off, but for some reason (call it price gouging) \\
around the second week of December the prices all went \\
up to about anywhere from between $70-$89 for the same \\
system. And the 11 piece system went up around $10 or \\
so in price also from the earlier sale price of $29. \\
So it looks okay, but if you look at the base, the part \\
where the blade locks into place doesn’t look as good \\
as in previous editions from a few years ago, but I \\
plan to be very gentle with it (example, I crush \\
very hard items like beans, ice, rice, etc. in the \\
blender first then pulverize them in the serving size \\
I want in the blender then switch to the whipping \\
blade for a finer flour, and use the cross cutting blade \\
first when making smoothies, then use the flat blade \\
if I need them finer/less pulpy). Special tip when making \\
smoothies, finely cut and freeze the fruits and \\
vegetables (if using spinach-lightly stew soften the \\
spinach then freeze until ready for use-and if making \\
sorbet, use a small to medium sized food processor) \\
that you plan to use that way you can avoid adding so \\
much ice if at all-when making your smoothie. \\
After about a year, the motor was making a funny noise. \\
I called customer service but the warranty expired \\
already, so I had to buy another one. FYI: The overall \\
quality has gone done in these types of products, so \\
they are kind of counting on brand recognition and \\
consumer loyalty to maintain sales. Got it in about \\
two days.
"""

reviews = [review_1, review_2, review_3, review_4]



# SYSTEM_PROMPT = """
# # Tarefa
# Sua tarefa é extrair informações relevantes do produto avaliado  \\
# no site de ecommerce para dar feedback \\
# ao departamento de vendas.

# # Formato da resposta
# Retorne o resumo em Markdown, usando um título `## Feedback` focando nas características relevantes para
# determinar o valor percebido pelo cliente. \\
# """

for i in range(len(reviews)):
    prompt = f"""
    Your task is to generate a short summary of a product \ 
    review from an ecommerce site. 

    Summarize the review below, delimited by triple \
    backticks in at most 20 words. 

    Review: ```{reviews[i]}```
    """

    def get_completion(prompt):
        ...

    response = get_completion(prompt)
    print(i, response, "\n")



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
