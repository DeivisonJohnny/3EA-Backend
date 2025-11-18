# 3EA Backend API

API REST que retorna uma lista de pessoas em JSON.

## Como rodar

```bash
# 1. Criar ambiente virtual
python3 -m venv venv

# 2. Ativar ambiente virtual
source venv/bin/activate

# 3. Instalar dependências
pip install -r requirements.txt

# 4. Rodar servidor
python manage.py runserver
```

## Endpoint

**GET** `http://localhost:8000/api/pessoas/`

Retorna:
```json
[
  {
    "nome": "Carlos",
    "email": "carlos@email.com"
  },
  {
    "nome": "João",
    "email": "joão@email.com"
  }
]
```
