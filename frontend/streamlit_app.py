import os
from decimal import Decimal
from html import escape
from typing import Any

import requests
import streamlit as st


API_URL = os.getenv("API_URL", "http://localhost:8000")


def apply_custom_styles() -> None:
    st.markdown(
        """
        <style>
            :root {
                --app-bg: #f6f8fb;
                --app-surface: #ffffff;
                --app-surface-muted: #f8fafc;
                --app-primary: #0f172a;
                --app-accent: #16a34a;
                --app-border: #dbe3ee;
                --app-text-muted: #64748b;
                --app-danger: #dc2626;
            }

            .stApp {
                background:
                    linear-gradient(180deg, #eef4ff 0, rgba(246, 248, 251, 0) 260px),
                    var(--app-bg);
            }

            .block-container {
                padding-top: 1.5rem;
                padding-bottom: 3rem;
                max-width: 1100px;
            }

            section.main h1,
            section.main h2,
            section.main h3,
            section.main p,
            section.main label {
                color: var(--app-primary);
                letter-spacing: 0;
            }

            section.main p,
            section.main label {
                color: #475569;
            }

            div[data-testid="stSidebar"] {
                background: #0f172a;
            }

            div[data-testid="stSidebar"] * {
                color: #f8fafc;
            }

            div[data-testid="stSidebar"] .stCaptionContainer,
            div[data-testid="stSidebar"] .stMarkdown p {
                color: #cbd5e1;
            }

            .hero-panel,
            .product-card,
            .empty-state {
                background: #ffffff;
                border: 1px solid var(--app-border);
                border-radius: 8px;
                box-shadow: 0 10px 28px rgba(15, 23, 42, 0.06);
            }

            .hero-panel {
                padding: 1.2rem 1.3rem;
                margin-bottom: 1rem;
            }

            .hero-kicker {
                color: var(--app-accent);
                font-size: 0.78rem;
                font-weight: 700;
                letter-spacing: .08em;
                text-transform: uppercase;
                margin-bottom: .35rem;
            }

            .hero-title {
                color: var(--app-primary);
                font-size: 2.15rem;
                font-weight: 750;
                line-height: 1.12;
                margin: 0;
            }

            .hero-copy {
                color: #475569;
                font-size: 1rem;
                line-height: 1.6;
                max-width: 720px;
                margin: .7rem 0 0;
            }

            .metric-strip {
                margin: .35rem 0 1.25rem;
            }

            div[data-testid="stMetric"] {
                background: var(--app-surface);
                border: 1px solid var(--app-border);
                border-radius: 8px;
                padding: .85rem 1rem;
                box-shadow: 0 8px 20px rgba(15, 23, 42, 0.05);
            }

            div[data-testid="stMetric"] label,
            div[data-testid="stMetric"] [data-testid="stMetricLabel"],
            div[data-testid="stMetric"] [data-testid="stMetricValue"] {
                color: var(--app-primary) !important;
            }

            div[data-testid="stMetric"] label,
            div[data-testid="stMetric"] [data-testid="stMetricLabel"] {
                color: #64748b !important;
            }

            .product-card {
                padding: 1rem 1.1rem;
                margin-bottom: .75rem;
            }

            .product-title {
                color: var(--app-primary);
                font-size: 1rem;
                font-weight: 700;
                margin: 0 0 .35rem;
            }

            .product-description {
                color: #475569;
                line-height: 1.55;
                margin: 0 0 .8rem;
            }

            .product-meta {
                align-items: center;
                display: flex;
                flex-wrap: wrap;
                gap: .5rem;
            }

            .product-price,
            .product-id {
                border-radius: 999px;
                display: inline-flex;
                font-size: .85rem;
                font-weight: 650;
                line-height: 1;
                padding: .45rem .65rem;
            }

            .product-price {
                background: #dcfce7;
                color: #166534;
            }

            .product-id {
                background: #e2e8f0;
                color: #334155;
            }

            .empty-state {
                color: #475569;
                padding: 1.25rem;
                text-align: center;
            }

            .section-note {
                color: var(--app-text-muted);
                margin-top: -.4rem;
                margin-bottom: 1rem;
            }

            div[data-testid="stAlert"] {
                border-radius: 8px;
            }

            div[data-testid="stAlert"] * {
                color: #7f1d1d !important;
            }

            .stTextInput input,
            .stTextArea textarea,
            .stNumberInput input,
            div[data-baseweb="select"] > div {
                background: #ffffff !important;
                border-color: var(--app-border) !important;
                color: var(--app-primary) !important;
            }

            .stTextInput input::placeholder,
            .stTextArea textarea::placeholder {
                color: #94a3b8 !important;
                opacity: 1;
            }

            .stButton > button,
            .stFormSubmitButton > button {
                border-radius: 8px;
                min-height: 44px;
                font-weight: 700;
                transition: background-color 180ms ease, border-color 180ms ease, box-shadow 180ms ease;
            }

            .stButton > button:focus,
            .stFormSubmitButton > button:focus {
                box-shadow: 0 0 0 3px rgba(34, 197, 94, .24);
            }

            div[data-baseweb="tab-list"] {
                gap: .5rem;
            }

            button[data-baseweb="tab"] {
                border-radius: 8px;
                color: #64748b;
                min-height: 44px;
                padding-inline: 1rem;
            }

            button[data-baseweb="tab"][aria-selected="true"] {
                color: #dc2626;
                font-weight: 700;
            }

            @media (max-width: 640px) {
                .block-container {
                    padding-left: 1rem;
                    padding-right: 1rem;
                }

                .hero-panel {
                    padding: 1rem;
                }
            }
        </style>
        """,
        unsafe_allow_html=True,
    )


def format_price(value: Any) -> str:
    return f"R$ {Decimal(str(value)):.2f}"


def request_api(
    method: str,
    path: str,
    show_error: bool = True,
    **kwargs: Any,
) -> Any:
    try:
        response = requests.request(method, f"{API_URL}{path}", timeout=10, **kwargs)
    except requests.RequestException as exc:
        if show_error:
            st.error(
                f"Nao foi possivel conectar com a API em {API_URL}. "
                f"Detalhe: {exc}"
            )
        return None

    if response.status_code == 204:
        return {}

    if response.status_code >= 400:
        detail = response.json().get("detail", response.text)
        st.error(f"Erro da API: {detail}")
        return None

    return response.json()


def list_products(show_error: bool = True) -> list[dict[str, Any]]:
    products = request_api("GET", "/products", show_error=show_error)
    return products if isinstance(products, list) else []


def create_product(name: str, description: str | None, price: Decimal) -> bool:
    payload = {
        "name": name,
        "description": description or None,
        "price": str(price),
    }
    return request_api("POST", "/products", json=payload) is not None


def update_product(
    product_id: int,
    name: str,
    description: str | None,
    price: Decimal,
) -> bool:
    payload = {
        "name": name,
        "description": description or None,
        "price": str(price),
    }
    return request_api("PUT", f"/products/{product_id}", json=payload) is not None


def delete_product(product_id: int) -> bool:
    return request_api("DELETE", f"/products/{product_id}") is not None


st.set_page_config(
    page_title="Produtos",
    page_icon=":material/inventory_2:",
    layout="wide",
)

apply_custom_styles()

health = request_api("GET", "/health", show_error=False)
products = list_products(show_error=False)
total_products = len(products)
total_value = sum(Decimal(str(product["price"])) for product in products)

st.markdown(
    """
    <section class="hero-panel">
        <div class="hero-kicker">Painel operacional</div>
        <h1 class="hero-title">Produtos</h1>
        <p class="hero-copy">
            Cadastre, acompanhe e mantenha o catálogo de produtos com uma visão
            rápida do status da API e dos registros disponíveis.
        </p>
    </section>
    """,
    unsafe_allow_html=True,
)

metric_total, metric_value, metric_api = st.columns(3)
with metric_total:
    st.metric("Produtos cadastrados", total_products)
with metric_value:
    st.metric("Valor total", format_price(total_value))
with metric_api:
    st.metric("Status da API", "Online" if health else "Indisponível")

if not health:
    st.warning(
        "API indisponivel no momento. Inicie o backend para cadastrar, editar ou excluir produtos."
    )

with st.sidebar:
    st.header("Produtos")
    st.caption("CRUD conectado ao backend FastAPI.")
    st.divider()
    st.subheader("Conexão")
    st.caption(f"Backend: {API_URL}")
    if health:
        st.success("API online")
    else:
        st.warning("API indisponível")
    st.divider()
    st.subheader("Resumo")
    st.write(f"Produtos: {total_products}")
    st.write(f"Valor total: {format_price(total_value)}")

tab_create, tab_list, tab_edit = st.tabs(["Cadastrar", "Produtos", "Editar"])

with tab_create:
    st.subheader("Cadastrar produto")
    st.markdown(
        '<p class="section-note">Preencha os dados principais para adicionar um novo item ao catálogo.</p>',
        unsafe_allow_html=True,
    )

    with st.form("create_product_form", clear_on_submit=True):
        name = st.text_input("Nome", placeholder="Ex.: Plano mensal")
        description = st.text_area(
            "Descrição",
            placeholder="Inclua detalhes úteis para identificar o produto.",
        )
        price = st.number_input(
            "Preço",
            min_value=0.01,
            step=0.01,
            format="%.2f",
            help="Informe o valor em reais.",
        )
        submitted = st.form_submit_button("Salvar produto", type="primary")

    if submitted:
        if not name.strip():
            st.error("Informe o nome do produto.")
        elif create_product(
            name=name,
            description=description,
            price=Decimal(str(price)),
        ):
            st.success("Produto cadastrado com sucesso.")
            st.rerun()

with tab_list:
    st.subheader("Produtos cadastrados")
    st.markdown(
        '<p class="section-note">Lista otimizada para leitura rápida, com preço e identificação em destaque.</p>',
        unsafe_allow_html=True,
    )

    if not products:
        st.markdown(
            """
            <div class="empty-state">
                Nenhum produto cadastrado ainda. Use a aba Cadastrar para criar o primeiro item.
            </div>
            """,
            unsafe_allow_html=True,
        )
    else:
        for product in products:
            product_name = escape(str(product["name"]))
            product_description = escape(
                str(product.get("description") or "Sem descrição")
            )
            col_info, col_action = st.columns([4, 1])

            with col_info:
                st.markdown(
                    f"""
                    <article class="product-card">
                        <p class="product-title">{product_name}</p>
                        <p class="product-description">{product_description}</p>
                        <div class="product-meta">
                            <span class="product-id">ID #{product["id"]}</span>
                            <span class="product-price">{format_price(product["price"])}</span>
                        </div>
                    </article>
                    """,
                    unsafe_allow_html=True,
                )

            with col_action:
                if st.button(
                    "Excluir",
                    key=f"delete_{product['id']}",
                    help="Remove este produto do banco.",
                ):
                    if delete_product(product["id"]):
                        st.success("Produto excluído.")
                        st.rerun()

with tab_edit:
    st.subheader("Editar produto")
    st.markdown(
        '<p class="section-note">Selecione um item, revise os campos e salve a alteração.</p>',
        unsafe_allow_html=True,
    )

    if not products:
        st.markdown(
            """
            <div class="empty-state">
                Nenhum produto disponível para edição.
            </div>
            """,
            unsafe_allow_html=True,
        )
    else:
        product_options = {
            f"#{product['id']} - {product['name']}": product
            for product in products
        }
        selected_label = st.selectbox(
            "Produto",
            options=list(product_options.keys()),
            help="Escolha o produto que será atualizado.",
        )
        selected_product = product_options[selected_label]

        with st.form("edit_product_form"):
            edited_name = st.text_input("Nome", value=selected_product["name"])
            edited_description = st.text_area(
                "Descrição",
                value=selected_product.get("description") or "",
            )
            edited_price = st.number_input(
                "Preço",
                min_value=0.01,
                step=0.01,
                format="%.2f",
                value=float(selected_product["price"]),
            )
            submitted = st.form_submit_button("Atualizar produto", type="primary")

        if submitted:
            if not edited_name.strip():
                st.error("Informe o nome do produto.")
            elif update_product(
                product_id=selected_product["id"],
                name=edited_name,
                description=edited_description,
                price=Decimal(str(edited_price)),
            ):
                st.success("Produto atualizado com sucesso.")
                st.rerun()
