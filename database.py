

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-0898ef347d1843848b0375e1d49609e5-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzM4MTc4NDAsInAiOnsicm9hIjp7Im5zIjpbIjAxOWNmZmM4LTI1MDEtN2Q5Ni05ZmM3LTE0OTEzOTQ1Yzc0NiJdfSwicnciOnsibnMiOlsiMDE5Y2ZmYzgtMjUwMS03ZDk2LTlmYzctMTQ5MTM5NDVjNzQ2Il19fSwicmlkIjoiNGM3MTVlMjMtYTZkOC00NDI1LTk2MjEtMzk4YTA4MmExNTdhIn0.tyaR0vkIFiW-UDiKR24D4GIDK-Oylta97HA3T3DDwTXLLZ47MLegh243ibUfpC1khcjy_IKDuJ_Q9vU1QDG4DQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

