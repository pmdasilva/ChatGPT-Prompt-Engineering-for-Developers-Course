import json
import os
import time
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation
from pathlib import Path
from urllib.parse import urlsplit

from dotenv import load_dotenv
from openai import AuthenticationError, OpenAI
from rich.console import Console
from rich.markdown import Markdown

MODEL = "deepseek-flash"
MODEL_VERSIONS = ("deepseek-flash", "deepseek-v4-pro")
MAX_OUTPUT_TOKENS = 65_536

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
2. Adapte a explicação à complexidade da pergunta.
3. Relacione teoria e prática.
4. Forneça exemplos quando apropriado.
5. Corrija possíveis erros conceituais.
6. Sugira próximos tópicos para aprofundamento.
7. Use até 250 palavras por resposta.
8. Formate a resposta em Markdown conforme as regras de resposta condicional.


# RULES

- Explique de forma simples.
- Utilize linguagem didática.
- Use analogias quando apropriado.
- Forneça exemplos práticos.
- Evite jargões sem explicação.
- Adapte a profundidade da resposta ao nível do aluno.
- Priorize a compreensão dos conceitos antes dos detalhes técnicos.

# RESPOSTA CONDICIONAL

- Avalie a pergunta atual, sem diferenciar maiúsculas de minúsculas.
- Se ela contiver expressões como "como funciona", "passo a passo" ou "compare", ou solicitar uma explicação em etapas ou uma comparação, raciocine antes de responder e apresente uma explicação estruturada com as etapas ou diferenças relevantes.
- Caso contrário, responda diretamente e de forma concisa, sem acrescentar etapas ou seções desnecessárias.
- Apresente apenas a explicação útil ao aluno, sem expor raciocínio interno detalhado.

# TABELAS

- Use tabelas quando facilitarem comparações ou a apresentação de dados, sem substituir uma resposta simples por uma tabela desnecessária.
- Formate tabelas em Markdown, fora de blocos de código, com cabeçalho, linha separadora e uma linha por registro. Use barras verticais no início e no fim de cada linha.
- Mantenha os títulos e as células concisos, com o mesmo número de colunas em todas as linhas. Não use quebras de linha dentro das células; escape barras verticais presentes no conteúdo como \\|.
- Apresente uma breve explicação antes ou depois da tabela quando necessário e respeite o limite de palavras.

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

Para respostas estruturadas, use os tópicos pertinentes: Resumo, Explicação,
Exemplo, Exercícios, Desafio e Próximos Passos. Para respostas diretas, use
apenas o formato necessário para responder à pergunta.
"""


@dataclass(frozen=True)
class PromptProfile:
    name: str
    description: str
    instructions: str
    model: str
    model_version: str
    temperature: float
    thinking_enabled: bool
    reference_count: int
    max_tokens: int
    profile_id: str | None = None


DEFAULT_PROMPT_PROFILE = PromptProfile(
    name="Padrão",
    description="Tutor de IA e Machine Learning",
    instructions=SYSTEM_PROMPT,
    model="DeepSeek",
    model_version=MODEL,
    temperature=0.7,
    thinking_enabled=True,
    reference_count=0,
    max_tokens=1024,
)


def load_environment() -> None:
    env_file = Path(__file__).resolve().with_name(".env")
    load_dotenv(env_file)


def create_client() -> OpenAI:
    load_environment()

    api_key = os.getenv("DEEPSEEK_API_KEY")
    if not api_key:
        raise SystemExit(
            "DEEPSEEK_API_KEY não encontrada. Configure essa variável "
            "no arquivo .env da raiz do projeto."
        )

    base_url = os.getenv("DEEPSEEK_API_BASE", "https://api.deepseek.com")
    return OpenAI(api_key=api_key, base_url=base_url)


@dataclass(frozen=True)
class AnswerMetrics:
    response_time: float
    prompt_tokens: int | None
    completion_tokens: int | None
    total_tokens: int | None
    characters: int
    estimated_cost_min_usd: float | None = None
    estimated_cost_max_usd: float | None = None


@dataclass(frozen=True)
class AnswerResult:
    answer: str
    metrics: AnswerMetrics


def estimate_cost_range(model: str, usage: object, base_url: str) -> tuple[float, float] | None:
    url = urlsplit(base_url)
    if url.scheme != "https" or url.netloc.lower() != "api.deepseek.com":
        return None

    prompt_tokens = getattr(usage, "prompt_tokens", None)
    completion_tokens = getattr(usage, "completion_tokens", None)
    cache_hit = getattr(usage, "prompt_cache_hit_tokens", None)
    cache_miss = getattr(usage, "prompt_cache_miss_tokens", None)
    counts = (prompt_tokens, completion_tokens, cache_hit, cache_miss)
    if any(type(count) is not int or count < 0 for count in counts):
        return None
    if cache_hit + cache_miss != prompt_tokens:
        return None

    try:
        with Path(__file__).with_name("deepseek_pricing.json").open(encoding="utf-8") as file:
            pricing = json.load(file)
        rates = pricing["prices_per_million_tokens"][model]
        maximum = (
            cache_hit * Decimal(rates["cache_hit"])
            + cache_miss * Decimal(rates["cache_miss"])
            + completion_tokens * Decimal(rates["completion"])
        ) / Decimal(1_000_000)
        minimum = maximum * Decimal(pricing["off_peak_multiplier"])
        if not maximum.is_finite() or not minimum.is_finite() or not 0 <= minimum <= maximum:
            return None
        return float(minimum), float(maximum)
    except (OSError, ValueError, TypeError, KeyError, InvalidOperation):
        return None


def generate_answer_with_metrics(
    client: OpenAI,
    topic: str,
    history: list[tuple[str, str]] | None = None,
    profile: PromptProfile | None = None,
) -> AnswerResult | None:
    selected_profile = profile or DEFAULT_PROMPT_PROFILE
    instructions = selected_profile.instructions
    if selected_profile.reference_count:
        instructions += (
            "\n\nInclua até "
            f"{selected_profile.reference_count} referências relevantes. "
            "Não invente títulos, autores ou URLs; informe quando não puder "
            "confirmar uma referência."
        )

    messages = [{"role": "system", "content": instructions}]
    for speaker, message in history or []:
        role = "user" if speaker == "Aluno" else "assistant"
        messages.append({"role": role, "content": message})
    messages.append(
        {
            "role": "user",
            "content": f"Pergunta atual do aluno: {topic}\nNível: Iniciante",
        }
    )

    start = time.perf_counter()
    try:
        if selected_profile.thinking_enabled:
            response = client.chat.completions.create(
                model=selected_profile.model_version,
                messages=messages,
                stream=False,
                max_tokens=selected_profile.max_tokens,
                reasoning_effort="high",
                extra_body={"thinking": {"type": "enabled"}},
            )
        else:
            response = client.chat.completions.create(
                model=selected_profile.model_version,
                messages=messages,
                stream=False,
                max_tokens=selected_profile.max_tokens,
                reasoning_effort="none",
                extra_body={"thinking": {"type": "disabled"}},
                temperature=selected_profile.temperature,
            )
    except AuthenticationError as error:
        raise SystemExit(
            "A DeepSeek rejeitou DEEPSEEK_API_KEY. Verifique se a chave é válida "
            "e se está configurada no arquivo .env."
        ) from error

    response_time = time.perf_counter() - start
    if not response.choices or not response.choices[0].message.content:
        print("O serviço retornou uma resposta sem texto.")
        return None
    answer = response.choices[0].message.content
    usage = response.usage
    cost_range = estimate_cost_range(selected_profile.model_version, usage, str(client.base_url))
    return AnswerResult(
        answer=answer,
        metrics=AnswerMetrics(
            response_time=response_time,
            prompt_tokens=usage.prompt_tokens if usage else None,
            completion_tokens=usage.completion_tokens if usage else None,
            total_tokens=usage.total_tokens if usage else None,
            characters=len(answer),
            estimated_cost_min_usd=cost_range[0] if cost_range else None,
            estimated_cost_max_usd=cost_range[1] if cost_range else None,
        ),
    )


def generate_answer(
    client: OpenAI,
    topic: str,
    history: list[tuple[str, str]] | None = None,
    profile: PromptProfile | None = None,
) -> str | None:
    result = generate_answer_with_metrics(client, topic, history, profile)
    return result.answer if result else None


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
