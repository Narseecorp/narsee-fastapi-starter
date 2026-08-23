# FastAPI Starter Kit (v1.0.0)

A production-ready FastAPI boilerplate with:

✔ JWT Authentication  
✔ PostgreSQL + SQLAlchemy  
✔ Alembic migrations  
✔ Docker + docker-compose  
✔ Clean architecture  
✔ Ready-to-deploy structure  

## Quickstart

1. Clone the repo  
2. Create `.env`  
3. Run:

docker-compose up --build

Visit:
- http://localhost:8000
- http://localhost:8000/docs

## License
Commercial license — redistribution prohibited.

narsee-fastapi-starter/
│
├── app/
│   ├── api/
│   │   ├── v1/
│   │   │   ├── routes.py
│   │   │   └── auth.py
│   ├── core/
│   │   ├── config.py
│   │   ├── security.py
│   │   └── logging.py
│   ├── db/
│   │   ├── session.py
│   │   ├── base.py
│   │   └── init_db.py
│   ├── models/
│   │   └── user.py
│   ├── services/
│   │   └── user_service.py
│   └── main.py
│
├── alembic/
│   ├── versions/
│   └── env.py
│
├── alembic.ini
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
