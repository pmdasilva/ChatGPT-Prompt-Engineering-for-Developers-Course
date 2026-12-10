import logging
from dataclasses import asdict
from functools import lru_cache
from typing import Literal

from fastapi import FastAPI, HTTPException, Query, Request
from fastapi.responses import HTMLResponse
from openai import OpenAI, OpenAIError
from pydantic import BaseModel, Field, field_validator
from pymongo.errors import PyMongoError

import chat_storage
from chatbot import (
    DEFAULT_PROMPT_PROFILE,
    MAX_OUTPUT_TOKENS,
    MODEL_VERSIONS,
    PromptProfile,
    create_client,
    generate_answer,
    generate_answer_with_metrics,
    load_environment,
)
from prompt_storage import (
    DuplicatePromptNameError,
    PromptStorageError,
    load_prompt_profiles,
    save_prompt_profile,
)
from web_ui import HTML_PAGE

load_environment()

app = FastAPI(title="Tutor de IA & Machine Learning")
logger = logging.getLogger(__name__)


@app.middleware("http")
async def protect_history_responses(request: Request, call_next):
    response = await call_next(request)
    if request.url.path.startswith("/api/conversations"):
        response.headers["Cache-Control"] = "no-store"
    return response


class PromptInput(BaseModel):
    name: str = Field(min_length=1, max_length=80)
    description: str = Field(default="", max_length=500)
    instructions: str = Field(min_length=1, max_length=20_000)
    model: Literal["DeepSeek"] = "DeepSeek"
    model_version: str
    temperature: float = Field(ge=0, le=2)
    thinking_enabled: bool
    reference_count: int = Field(ge=0, le=100)
    max_tokens: int = Field(ge=1, le=MAX_OUTPUT_TOKENS)

    @field_validator("name", "instructions")
    @classmethod
    def require_nonblank(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("Este campo não pode ficar vazio.")
        return value.strip()

    @field_validator("description")
    @classmethod
    def clean_description(cls, value: str) -> str:
        return value.strip()

    @field_validator("model_version")
    @classmethod
    def validate_model_version(cls, value: str) -> str:
        if value not in MODEL_VERSIONS:
            raise ValueError("Versão de modelo não suportada.")
        return value

    def to_profile(self, profile_id: str | None = None) -> PromptProfile:
        return PromptProfile(
            name=self.name,
            description=self.description,
            instructions=self.instructions,
            model=self.model,
            model_version=self.model_version,
            temperature=self.temperature,
            thinking_enabled=self.thinking_enabled,
            reference_count=self.reference_count,
            max_tokens=self.max_tokens,
            profile_id=profile_id,
        )


class ChatTurn(BaseModel):
    role: Literal["user", "assistant"]
    content: str = Field(min_length=1, max_length=8_000)


class ChatInput(BaseModel):
    message: str = Field(min_length=1, max_length=8_000)
    prompt_name: str = Field(min_length=1, max_length=80)
    history: list[ChatTurn] = Field(default_factory=list, max_length=12)

    @field_validator("message")
    @classmethod
    def require_nonblank_message(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("A mensagem não pode ficar vazia.")
        return value.strip()


class ChatExchange(BaseModel):
    message: str = Field(min_length=1, max_length=8_000)
    answer: str = Field(min_length=1, max_length=1_000_000)


class NewChatExchange(ChatExchange):
    prompt_name: str = Field(min_length=1, max_length=80)


def _history_call(function, *args):
    try:
        return function(*args)
    except (chat_storage.ChatStorageError, PyMongoError, OSError, ValueError):
        logger.exception("Falha ao acessar histórico de conversas.")
        raise HTTPException(status_code=503, detail="Não foi possível acessar o histórico.")


@app.get("/api/conversations")
def conversations() -> list[dict]:
    return _history_call(chat_storage.list_conversations)


@app.get("/api/conversations/{conversation_id}")
def conversation(conversation_id: str) -> dict:
    result = _history_call(chat_storage.get_conversation, conversation_id)
    if result is None:
        raise HTTPException(status_code=404, detail="Conversa não encontrada.")
    return result


@app.post("/api/conversations", status_code=201)
def create_conversation(payload: NewChatExchange) -> dict:
    result = _history_call(
        chat_storage.create_conversation, payload.message, payload.answer, payload.prompt_name
    )
    return {"id": result["_id"]}


@app.post("/api/conversations/{conversation_id}/exchanges")
def add_exchange(conversation_id: str, payload: NewChatExchange) -> dict:
    saved = _history_call(
        chat_storage.append_exchange, conversation_id, payload.message, payload.answer, payload.prompt_name
    )
    if not saved:
        raise HTTPException(status_code=404, detail="Conversa não encontrada.")
    return {"ok": True}


@app.delete("/api/conversations/{conversation_id}")
def delete_conversation(conversation_id: str) -> dict:
    if not _history_call(chat_storage.delete_conversation, conversation_id):
        raise HTTPException(status_code=404, detail="Conversa não encontrada.")
    return {"ok": True}


@lru_cache(maxsize=1)
def _get_client() -> OpenAI:
    try:
        return create_client()
    except SystemExit as error:
        raise HTTPException(status_code=503, detail=str(error)) from error


def _get_profiles() -> list[PromptProfile]:
    try:
        return load_prompt_profiles()
    except PromptStorageError as error:
        raise HTTPException(status_code=503, detail=str(error)) from error
    except (PyMongoError, OSError, ValueError, TypeError) as error:
        logger.exception("Falha ao carregar perfis de prompt.")
        raise HTTPException(
            status_code=503,
            detail="Não foi possível carregar os prompts.",
        ) from error


def _get_profile(name: str) -> PromptProfile:
    if name == DEFAULT_PROMPT_PROFILE.name:
        return DEFAULT_PROMPT_PROFILE

    profile = next(
        (profile for profile in _get_profiles() if profile.name == name),
        None,
    )
    if profile is None:
        raise HTTPException(status_code=404, detail="Prompt não encontrado.")
    return profile


def _save_profile(
    profile: PromptProfile,
    previous_name: str | None = None,
) -> PromptProfile:
    try:
        return save_prompt_profile(profile, previous_name=previous_name)
    except DuplicatePromptNameError as error:
        raise HTTPException(
            status_code=409,
            detail="Já existe um prompt com esse nome.",
        ) from error
    except PromptStorageError as error:
        raise HTTPException(status_code=503, detail=str(error)) from error
    except (PyMongoError, OSError, ValueError, TypeError) as error:
        logger.exception("Falha ao salvar perfil de prompt.")
        raise HTTPException(
            status_code=503,
            detail="Não foi possível salvar o prompt.",
        ) from error


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return HTML_PAGE


@app.get("/api/prompts")
def list_prompts() -> list[dict]:
    return [
        asdict(DEFAULT_PROMPT_PROFILE),
        *(asdict(profile) for profile in _get_profiles()),
    ]


@app.post("/api/prompts", status_code=201)
def create_prompt(payload: PromptInput) -> dict:
    if payload.name.casefold() == DEFAULT_PROMPT_PROFILE.name.casefold():
        raise HTTPException(
            status_code=422,
            detail="Esse nome é reservado para o prompt padrão.",
        )
    profile = _save_profile(payload.to_profile())
    return asdict(profile)


@app.put("/api/prompts")
def update_prompt(
    payload: PromptInput,
    previous_name: str = Query(min_length=1, max_length=80),
) -> dict:
    if payload.name.casefold() == DEFAULT_PROMPT_PROFILE.name.casefold():
        raise HTTPException(
            status_code=422,
            detail="Esse nome é reservado para o prompt padrão.",
        )

    existing = next(
        (profile for profile in _get_profiles() if profile.name == previous_name),
        None,
    )
    if existing is None:
        raise HTTPException(status_code=404, detail="Prompt não encontrado.")

    profile = _save_profile(
        payload.to_profile(profile_id=existing.profile_id),
        previous_name=previous_name,
    )
    return asdict(profile)


@app.post("/api/chat")
def chat(payload: ChatInput) -> dict[str, str]:
    profile = _get_profile(payload.prompt_name)
    history = [
        ("Aluno" if turn.role == "user" else "Tutor", turn.content)
        for turn in payload.history
    ]
    try:
        answer = generate_answer(
            _get_client(),
            payload.message,
            history,
            profile,
        )
    except HTTPException:
        raise
    except SystemExit as error:
        raise HTTPException(status_code=502, detail=str(error)) from error
    except OpenAIError as error:
        logger.exception("Falha ao consultar o modelo.")
        raise HTTPException(
            status_code=502,
            detail="Falha ao consultar o modelo. Tente novamente.",
        ) from error

    if answer is None:
        raise HTTPException(
            status_code=502,
            detail="O modelo não retornou uma resposta.",
        )
    return {"answer": answer}


@app.post("/api/playground")
def playground(payload: ChatInput) -> dict:
    profile = _get_profile(payload.prompt_name)
    try:
        result = generate_answer_with_metrics(_get_client(), payload.message, [], profile)
    except HTTPException:
        raise
    except SystemExit as error:
        raise HTTPException(status_code=502, detail=str(error)) from error
    except OpenAIError as error:
        logger.exception("Falha ao consultar o modelo.")
        raise HTTPException(
            status_code=502,
            detail="Falha ao consultar o modelo. Tente novamente.",
        ) from error

    if result is None:
        raise HTTPException(
            status_code=502,
            detail="O modelo não retornou uma resposta.",
        )
    return {"answer": result.answer, "metrics": asdict(result.metrics)}
