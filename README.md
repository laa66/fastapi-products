How to run: 

```bash
docker compose up -d

python3 -m venv venv
source venv/bin/activate
pip install fastapi uvicorn[standard] sqlalchemy psycopg2-binary pydantic alembic

alembic upgrade head

uvicorn app.main:app --reload
```
