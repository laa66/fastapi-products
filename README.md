 1995  source /home/laa66/repo/studies/fastapi-products/venv/bin/activate
 1996  docker compose up -d
 1997  pip install fastapi uvicorn[standard] sqlalchemy psycopg2-binary pydantic alembic
 1998  alembic init alembic
 1999  alembic revision --autogenerate -m "create products table"
 2000  alembic upgrade head
 2001  uvicorn app.main:app --reload
 2002  alembic init alembic
 2003  uvicorn app.main:app --reload
 2004  docker compose down -v
 2005  docker-compose up -d
 2006  docker ps
 2007  alembic upgrade head
 2008  source venv/bin/activate
 2009  uvicorn app.main:app --reload
 2010  alembic upgrade head
 2011  uvicorn app.main:app --reload
 2012  clear
 2013  alembic init alembic
 2014  alembic revision --autogenerate -m "create products table"
 2015  docker compose down -v
 2016  docker compose up -d
 2017  alembic revision --autogenerate -m "create products table"
 2018  alembic upgrade head
 2019  uvicorn app.main:app --reload
 2020  clera
 2021  git status
 2022  history