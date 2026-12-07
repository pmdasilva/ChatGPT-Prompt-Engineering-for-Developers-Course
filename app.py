import logging

import streamlit as st
from pymongo.errors import PyMongoError

from chatbot import (
    DEFAULT_PROMPT_PROFILE,
    MAX_OUTPUT_TOKENS,
    MODEL_VERSIONS,
    PromptProfile,
    create_client,
    generate_answer,
    load_environment,
)
from prompt_storage import (
    DuplicatePromptNameError,
    PromptStorageError,
    load_prompt_profiles,
    save_prompt_profile,
)

load_environment()

st.set_page_config(
    page_title="Tutor de IA & Machine Learning",
    page_icon="🤖",
    layout="centered",
)

def open_prompt_dialog(mode: str, profile: PromptProfile) -> None:
    st.session_state.prompt_form_id += 1
    st.session_state.prompt_dialog_mode = mode
    st.session_state.prompt_dialog_profile = profile
    st.session_state.editing_prompt_name = profile.name if mode == "edit" else None
    st.session_state.show_prompt_dialog = True


@st.dialog("Configuração do prompt")
def prompt_dialog() -> None:
    form_id = st.session_state.prompt_form_id
    prefix = f"new_prompt_{form_id}"
    initial_profile = st.session_state.prompt_dialog_profile
    is_editing = st.session_state.prompt_dialog_mode == "edit"

    st.subheader("Editar prompt" if is_editing else "Adicionar novo prompt")

    name = st.text_input(
        "Nome do prompt",
        value=initial_profile.name if is_editing else "",
        key=f"{prefix}_name",
    )
    description = st.text_input(
        "Dados/descrição",
        value=initial_profile.description,
        key=f"{prefix}_description",
    )
    instructions = st.text_area(
        "Instrução do prompt",
        value=initial_profile.instructions,
        height=240,
        key=f"{prefix}_instructions",
    )
    model = st.selectbox(
        "Modelo",
        ["DeepSeek"],
        index=0,
        key=f"{prefix}_model",
    )
    model_version = (
        initial_profile.model_version
        if initial_profile.model_version in MODEL_VERSIONS
        else MODEL_VERSIONS[0]
    )
    model_version = st.selectbox(
        "Versão do modelo",
        MODEL_VERSIONS,
        index=MODEL_VERSIONS.index(model_version),
        key=f"{prefix}_model_version",
    )
    thinking_enabled = st.toggle(
        "Ativar thinking",
        value=initial_profile.thinking_enabled,
        help="Com thinking ligado, o DeepSeek ignora a temperatura.",
        key=f"{prefix}_thinking",
    )
    temperature = st.slider(
        "Temperatura",
        min_value=0.0,
        max_value=2.0,
        value=initial_profile.temperature,
        step=0.1,
        disabled=thinking_enabled,
        key=f"{prefix}_temperature",
    )
    reference_count = st.number_input(
        "Quantidade de referências",
        min_value=0,
        value=initial_profile.reference_count,
        step=1,
        help="As referências são geradas pelo modelo e não são verificadas por busca externa.",
        key=f"{prefix}_references",
    )
    max_tokens = st.number_input(
        "Tokens máximos por resposta",
        min_value=1,
        max_value=MAX_OUTPUT_TOKENS,
        value=initial_profile.max_tokens,
        step=256,
        key=f"{prefix}_max_tokens",
    )

    save_column, cancel_column = st.columns(2)
    with save_column:
        save_clicked = st.button(
            "Salvar",
            type="primary",
            use_container_width=True,
            key=f"{prefix}_save",
        )
    with cancel_column:
        cancel_clicked = st.button(
            "Cancelar",
            use_container_width=True,
            key=f"{prefix}_cancel",
        )

    if cancel_clicked:
        st.session_state.show_prompt_dialog = False
        st.rerun()

    if save_clicked:
        cleaned_name = name.strip()
        if not cleaned_name or not instructions.strip():
            st.error("Informe o nome e a instrução do prompt.")
            return
        if cleaned_name.casefold() == DEFAULT_PROMPT_PROFILE.name.casefold():
            st.error("Esse nome é reservado para o prompt padrão.")
            return
        editing_name = st.session_state.editing_prompt_name
        if any(
            profile.name.casefold() == cleaned_name.casefold()
            and profile.name.casefold() != (editing_name or "").casefold()
            for profile in st.session_state.prompt_profiles
        ):
            st.error("Já existe um prompt com esse nome.")
            return

        profile = PromptProfile(
            name=cleaned_name,
            description=description.strip(),
            instructions=instructions.strip(),
            model=model,
            model_version=model_version,
            temperature=temperature,
            thinking_enabled=thinking_enabled,
            reference_count=reference_count,
            max_tokens=max_tokens,
            profile_id=initial_profile.profile_id if is_editing else None,
        )
        profiles = list(st.session_state.prompt_profiles)
        if is_editing:
            profile_index = next(
                (
                    index
                    for index, saved_profile in enumerate(profiles)
                    if saved_profile.name == editing_name
                ),
                None,
            )
            if profile_index is None:
                st.error("O prompt que você tentou editar não foi encontrado.")
                return

        try:
            profile = save_prompt_profile(
                profile,
                previous_name=editing_name if is_editing else None,
            )
        except DuplicatePromptNameError:
            st.error("Já existe um prompt com esse nome.")
            return
        except (PromptStorageError, OSError, PyMongoError, ValueError, TypeError):
            logging.exception("Falha ao salvar perfil de prompt.")
            st.error(
                "Não foi possível salvar o prompt. Verifique a configuração "
                "do armazenamento e tente novamente."
            )
            return

        if is_editing:
            profiles[profile_index] = profile
        else:
            profiles.append(profile)
        st.session_state.prompt_profiles = profiles
        st.session_state.active_prompt_name = profile.name
        st.session_state.prompt_saved = (
            "Prompt atualizado e ativado."
            if is_editing
            else "Prompt salvo e ativado."
        )
        st.session_state.show_prompt_dialog = False
        st.rerun()


st.title("🤖 Tutor de IA & Machine Learning")
st.caption("Tire dúvidas e aprenda IA passo a passo.")

if "prompt_profiles" not in st.session_state:
    try:
        st.session_state.prompt_profiles = load_prompt_profiles()
    except (PromptStorageError, OSError, PyMongoError, ValueError, TypeError):
        logging.exception("Falha ao carregar perfis de prompt.")
        st.error(
            "Não foi possível carregar os prompts. Verifique a configuração "
            "do armazenamento e a conexão com o banco de dados."
        )
        st.stop()
if "active_prompt_name" not in st.session_state:
    st.session_state.active_prompt_name = DEFAULT_PROMPT_PROFILE.name
if "prompt_form_id" not in st.session_state:
    st.session_state.prompt_form_id = 0
if "show_prompt_dialog" not in st.session_state:
    st.session_state.show_prompt_dialog = False
if "prompt_dialog_mode" not in st.session_state:
    st.session_state.prompt_dialog_mode = "add"
if "prompt_dialog_profile" not in st.session_state:
    st.session_state.prompt_dialog_profile = DEFAULT_PROMPT_PROFILE
if "editing_prompt_name" not in st.session_state:
    st.session_state.editing_prompt_name = None
if "messages" not in st.session_state:
    st.session_state.messages = []

prompt_profiles = st.session_state.prompt_profiles
prompt_names = [DEFAULT_PROMPT_PROFILE.name] + [
    profile.name for profile in prompt_profiles
]
if st.session_state.active_prompt_name not in prompt_names:
    st.session_state.active_prompt_name = DEFAULT_PROMPT_PROFILE.name
if st.session_state.get("playground_prompt_name") not in prompt_names:
    st.session_state.playground_prompt_name = st.session_state.active_prompt_name
active_profile = next(
    (
        profile
        for profile in prompt_profiles
        if profile.name == st.session_state.active_prompt_name
    ),
    DEFAULT_PROMPT_PROFILE,
)

with st.sidebar:
    st.header("Seu chat")
    st.write(
        "Converse sobre conceitos, técnicas e aplicações de IA e Machine Learning."
    )
    if st.button("Atualizar prompts compartilhados", use_container_width=True):
        try:
            st.session_state.prompt_profiles = load_prompt_profiles()
        except (PromptStorageError, OSError, PyMongoError, ValueError, TypeError):
            logging.exception("Falha ao atualizar perfis de prompt.")
            st.error("Não foi possível atualizar a lista de prompts.")
        else:
            st.rerun()
    if st.button("Limpar conversa", use_container_width=True):
        st.session_state.messages = []
    st.caption(f"Prompt ativo: {active_profile.name}")

chat_tab, config_tab, playground_tab = st.tabs(
    ["Chat", "Configuração do prompt", "Playground"]
)

with chat_tab:
    if not st.session_state.messages:
        st.info("Comece com uma pergunta, por exemplo: **O que é overfitting?**")

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    try:
        client = create_client()
    except SystemExit as error:
        st.error(str(error))
        st.stop()

    if question := st.chat_input("Escreva sua pergunta sobre IA..."):
        history = [
            ("Aluno" if message["role"] == "user" else "Tutor", message["content"])
            for message in st.session_state.messages[-12:]
        ]
        st.session_state.messages.append({"role": "user", "content": question})

        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):
            try:
                with st.spinner("Preparando uma explicação..."):
                    answer = generate_answer(
                        client,
                        question,
                        history,
                        active_profile,
                    )
            except SystemExit as error:
                st.error(str(error))
                st.stop()

            if answer is None:
                st.error(
                    "Não foi possível gerar uma resposta. Tente novamente em instantes."
                )
            else:
                st.markdown(answer)
                st.session_state.messages.append(
                    {"role": "assistant", "content": answer}
                )

with config_tab:
    st.subheader("Prompts salvos")
    st.caption("Os prompts são compartilhados com os demais visitantes do app.")
    selected_name = st.selectbox(
        "Prompt ativo",
        prompt_names,
        key="active_prompt_name",
    )
    active_profile = next(
        (
            profile
            for profile in prompt_profiles
            if profile.name == selected_name
        ),
        DEFAULT_PROMPT_PROFILE,
    )
    st.caption(active_profile.description or "Sem descrição.")
    st.write(f"**Modelo:** {active_profile.model}")
    st.write(f"**Versão:** {active_profile.model_version}")
    st.write(f"**Thinking:** {'Ativado' if active_profile.thinking_enabled else 'Desativado'}")
    st.write(f"**Temperatura:** {active_profile.temperature}")
    st.write(f"**Referências:** {active_profile.reference_count}")
    st.write(f"**Tokens máximos:** {active_profile.max_tokens}")

    if saved_message := st.session_state.get("prompt_saved"):
        st.success(saved_message)
        del st.session_state.prompt_saved

    add_column, edit_column = st.columns(2)
    with add_column:
        if st.button("Adicionar novo prompt", type="primary"):
            open_prompt_dialog("add", DEFAULT_PROMPT_PROFILE)
    with edit_column:
        if st.button(
            "Editar prompt ativo",
            disabled=selected_name == DEFAULT_PROMPT_PROFILE.name,
        ):
            open_prompt_dialog("edit", active_profile)

with playground_tab:
    st.subheader("Teste seus prompts")
    prompt_column, message_column = st.columns(2)
    with prompt_column:
        selected_playground_name = st.selectbox(
            "Selecionar prompt",
            prompt_names,
            key="playground_prompt_name",
        )
    with message_column:
        test_message = st.text_input("Digite uma mensagem", key="playground_message")

    if st.button("Executar teste", type="primary"):
        st.session_state.playground_result = None
        if not test_message.strip():
            st.error("Digite uma mensagem para testar o prompt.")
        else:
            playground_profile = next(
                (
                    profile
                    for profile in prompt_profiles
                    if profile.name == selected_playground_name
                ),
                DEFAULT_PROMPT_PROFILE,
            )
            try:
                with st.spinner("Executando o teste..."):
                    answer = generate_answer(
                        client,
                        test_message.strip(),
                        profile=playground_profile,
                    )
            except SystemExit as error:
                st.error(str(error))
                st.stop()

            if answer is None:
                st.error("O modelo não retornou uma resposta.")
            else:
                st.session_state.playground_result = {
                    "prompt_name": playground_profile.name,
                    "message": test_message.strip(),
                    "answer": answer,
                }

    if result := st.session_state.get("playground_result"):
        st.markdown(f"**Prompt:** {result['prompt_name']}")
        st.markdown(f"**Mensagem:** {result['message']}")
        st.markdown("**Resposta:**")
        st.markdown(result["answer"])

if st.session_state.show_prompt_dialog:
    prompt_dialog()
