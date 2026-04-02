

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-fe2166175b0347a1b7ba4fb89412ebde-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzUxMTk2MzgsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ0ZDVmLWZiMDEtNzI0MC05ZmI1LTZhMzQ5Nzc0YWY3MSJdfSwicnciOnsibnMiOlsiMDE5ZDRkNWYtZmIwMS03MjQwLTlmYjUtNmEzNDk3NzRhZjcxIl19fSwicmlkIjoiZjVjM2ExM2UtOTgzMS00ZjU0LThlZjQtOTU0NmE5MTM5NTg5In0.zbQlNaRtb1dW9c-X8WKJdBNIkoytY6_qdf2bndFNInNygA5OmCcIQ2fr20D_HmHEFsrOt8c_UsTi1oX1JtcJBQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

