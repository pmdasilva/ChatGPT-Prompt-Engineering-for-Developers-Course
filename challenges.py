from datetime import date, datetime, timezone

import chat_storage
from pymongo.errors import DuplicateKeyError


CHALLENGES = {
    "python": [
        ("Soma de pares", "Escreva uma função soma_pares(numeros) que retorne a soma dos números pares de uma lista. Uma lista vazia deve retornar 0."),
        ("Contagem de palavras", "Escreva uma função contar_palavras(texto) que retorne a quantidade de palavras separadas por espaços. Texto vazio deve retornar 0."),
        ("Remover duplicatas", "Escreva uma função unicos(valores) que retorne uma lista sem valores duplicados, preservando a ordem original."),
        ("Maior valor", "Escreva uma função maior_valor(numeros) que retorne o maior número de uma lista não vazia, sem usar max."),
        ("Palíndromo", "Escreva uma função eh_palindromo(texto) que verifique se o texto é igual quando lido ao contrário, ignorando espaços e diferenças entre maiúsculas e minúsculas."),
        ("Frequência de itens", "Escreva uma função frequencias(valores) que retorne um dicionário com a quantidade de ocorrências de cada item de uma lista de strings."),
        ("Média da turma", "Escreva uma função media(notas) que retorne a média das notas e retorne None quando a lista estiver vazia."),
        ("Números primos", "Escreva uma função eh_primo(numero) que retorne True apenas para números inteiros primos positivos."),
        ("Inverter dicionário", "Escreva uma função inverter(dados) que receba um dicionário com valores únicos e retorne outro com chaves e valores trocados."),
        ("Busca por prefixo", "Escreva uma função filtrar_prefixo(palavras, prefixo) que retorne as palavras iniciadas pelo prefixo, ignorando diferenças entre maiúsculas e minúsculas e preservando a ordem."),
    ],
    "javascript": [
        ("Soma de pares", "Escreva uma função somaPares(numeros) que retorne a soma dos números pares de um array. Um array vazio deve retornar 0."),
        ("Contagem de palavras", "Escreva uma função contarPalavras(texto) que retorne a quantidade de palavras separadas por espaços. Texto vazio deve retornar 0."),
        ("Remover duplicatas", "Escreva uma função unicos(valores) que retorne um array sem valores duplicados, preservando a ordem original."),
        ("Maior valor", "Escreva uma função maiorValor(numeros) que retorne o maior número de um array não vazio, sem usar Math.max."),
        ("Palíndromo", "Escreva uma função ehPalindromo(texto) que verifique se o texto é igual quando lido ao contrário, ignorando espaços e diferenças entre maiúsculas e minúsculas."),
        ("Frequência de itens", "Escreva uma função frequencias(valores) que retorne um objeto com a quantidade de ocorrências de cada item de um array de strings."),
        ("Média da turma", "Escreva uma função media(notas) que retorne a média das notas e retorne null quando o array estiver vazio."),
        ("Números primos", "Escreva uma função ehPrimo(numero) que retorne true apenas para números inteiros primos positivos."),
        ("Agrupar por categoria", "Escreva uma função agruparPorCategoria(itens) que receba objetos com nome e categoria e retorne um objeto com os itens agrupados por categoria."),
        ("Busca por prefixo", "Escreva uma função filtrarPrefixo(palavras, prefixo) que retorne as palavras iniciadas pelo prefixo, ignorando diferenças entre maiúsculas e minúsculas e preservando a ordem."),
    ],
    "ia": [
        ("Treino e teste", "Explique a diferença entre conjuntos de treinamento e teste e dê um exemplo de vazamento de dados."),
        ("Overfitting", "Explique o que é overfitting, como identificá-lo e apresente uma forma de reduzi-lo."),
        ("Avaliação de modelos", "Explique precisão e recall e dê um exemplo de situação em que recall é especialmente importante."),
        ("Aprendizado supervisionado", "Explique aprendizado supervisionado e dê exemplos de um problema de classificação e outro de regressão."),
        ("Dados desbalanceados", "Explique por que a acurácia pode ser enganosa em um conjunto de dados desbalanceado e indique uma métrica alternativa."),
        ("Validação cruzada", "Explique a validação cruzada k-fold e como ela ajuda a avaliar um modelo."),
        ("Viés e variância", "Explique a relação entre viés e variância e dê exemplos de subajuste e sobreajuste."),
        ("Embeddings", "Explique o que são embeddings e dê um exemplo de uso em busca semântica."),
        ("Engenharia de prompt", "Escreva um prompt para resumir uma notícia em três tópicos e explique como ele delimita a tarefa e o formato da resposta."),
        ("IA responsável", "Apresente dois riscos de um sistema de IA usado em seleção de candidatos e uma medida de mitigação para cada risco."),
    ],
}
XP_PER_CHALLENGE = 25
XP_PER_LEVEL = 100
EXPANDED_CHALLENGES_START = date(2026, 12, 12)


def daily_challenge(subject: str, day: date | None = None) -> dict:
    if subject not in CHALLENGES:
        raise ValueError("Tema de desafio inválido.")
    day = day or datetime.now(timezone.utc).date()
    options = CHALLENGES[subject]
    count = len(options) if day >= EXPANDED_CHALLENGES_START else 3
    title, description = options[day.toordinal() % count]
    return {
        "id": f"{day.isoformat()}:{subject}",
        "date": day.isoformat(),
        "subject": subject,
        "title": title,
        "description": description,
        "xp": XP_PER_CHALLENGE,
    }


def progress(completed_count: int) -> dict:
    xp = completed_count * XP_PER_CHALLENGE
    return {
        "xp": xp,
        "level": xp // XP_PER_LEVEL + 1,
        "level_xp": xp % XP_PER_LEVEL,
        "next_level_xp": XP_PER_LEVEL,
        "completed_count": completed_count,
    }


def get_collection():
    return chat_storage.get_collection().database["challenge_completions"]


def get_completion(challenge_id: str) -> dict | None:
    return get_collection().find_one({"_id": challenge_id})


def list_completions() -> list[dict]:
    return list(get_collection().find().sort("completed_at", -1))


def get_progress() -> dict:
    return progress(get_collection().count_documents({}))


def save_completion(challenge: dict, answer: str, feedback: str) -> bool:
    record = {
        "_id": challenge["id"],
        "challenge": challenge,
        "answer": answer,
        "feedback": feedback,
        "completed_at": datetime.now(timezone.utc).isoformat(),
    }
    try:
        get_collection().insert_one(record)
    except DuplicateKeyError:
        return False
    return True