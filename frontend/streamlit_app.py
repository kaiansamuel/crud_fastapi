import os
from decimal import Decimal
from typing import Any

import requests
import streamlit as st


API_URL = os.getenv("API_URL", "http://localhost:8000")


def request_api(method: str, path: str, **kwargs: Any) -> Any:
    try:
        response = requests.request(method, f"{API_URL}{path}", timeout=10, **kwargs)
    except requests.RequestException as exc:
        st.error(f"Erro ao conectar com a API: {exc}")
        return None

    if response.status_code == 204:
        return {}

    if response.status_code >= 400:
        detail = response.json().get("detail", response.text)
        st.error(f"Erro da API: {detail}")
        return None

    return response.json()


def list_products() -> list[dict[str, Any]]:
    products = request_api("GET", "/products")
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
    page_icon="📦",
    layout="wide",
)

st.title("CRUD de Produtos")
st.caption(f"Backend: {API_URL}")

with st.sidebar:
    st.header("Status")
    health = request_api("GET", "/health")
    if health:
        st.success("API online")
    else:
        st.warning("API indisponível")

tab_create, tab_list, tab_edit = st.tabs(["Cadastrar", "Produtos", "Editar"])

with tab_create:
    st.subheader("Cadastrar produto")

    with st.form("create_product_form", clear_on_submit=True):
        name = st.text_input("Nome")
        description = st.text_area("Descrição")
        price = st.number_input("Preço", min_value=0.01, step=0.01, format="%.2f")
        submitted = st.form_submit_button("Salvar produto")

    if submitted:
        if create_product(name=name, description=description, price=Decimal(str(price))):
            st.success("Produto cadastrado com sucesso.")

with tab_list:
    st.subheader("Produtos cadastrados")

    products = list_products()
    if not products:
        st.info("Nenhum produto cadastrado.")
    else:
        for product in products:
            col_info, col_action = st.columns([4, 1])

            with col_info:
                st.markdown(f"**#{product['id']} - {product['name']}**")
                st.write(product.get("description") or "Sem descrição")
                st.write(f"Preço: R$ {Decimal(str(product['price'])):.2f}")

            with col_action:
                if st.button("Excluir", key=f"delete_{product['id']}"):
                    if delete_product(product["id"]):
                        st.success("Produto excluído.")
                        st.rerun()

            st.divider()

with tab_edit:
    st.subheader("Editar produto")

    products = list_products()
    if not products:
        st.info("Nenhum produto disponível para edição.")
    else:
        product_options = {
            f"#{product['id']} - {product['name']}": product
            for product in products
        }
        selected_label = st.selectbox("Produto", options=list(product_options.keys()))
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
            submitted = st.form_submit_button("Atualizar produto")

        if submitted:
            if update_product(
                product_id=selected_product["id"],
                name=edited_name,
                description=edited_description,
                price=Decimal(str(edited_price)),
            ):
                st.success("Produto atualizado com sucesso.")
                st.rerun()
