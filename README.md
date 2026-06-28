# CRUD com FastAPI e PostgreSQL

API simples em Python usando FastAPI, SQLAlchemy e PostgreSQL.

## Requisitos

- Python 3.11+
- Docker e Docker Compose

## Como executar

Crie o arquivo de ambiente:

```bash
cp .env.example .env
```

Suba o PostgreSQL:

```bash
docker compose up -d
```

Neste projeto, o PostgreSQL do Docker fica exposto na porta `5433` do host para evitar conflito com instalações locais na porta `5432`.

Crie e ative um ambiente virtual:

```bash
python -m venv .venv
source .venv/bin/activate
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

Execute a API:

```bash
uvicorn app.main:app --reload
```

A documentação interativa ficará disponível em:

- http://localhost:8000/docs
- http://localhost:8000/redoc

Em outro terminal, execute o frontend em Streamlit:

```bash
streamlit run frontend/streamlit_app.py
```

O frontend ficará disponível em:

- http://localhost:8501

Se a API estiver em outro endereço, informe a variável `API_URL`:

```bash
API_URL=http://localhost:8000 streamlit run frontend/streamlit_app.py
```

## Endpoints

- `GET /health`
- `POST /products`
- `GET /products`
- `GET /products/{product_id}`
- `PUT /products/{product_id}`
- `DELETE /products/{product_id}`

## Exemplo de produto

```json
{
  "name": "Produto teste",
  "description": "Descrição opcional",
  "price": "99.90"
}
```
