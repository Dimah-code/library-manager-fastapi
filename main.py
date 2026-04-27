from fastapi import FastAPI

from routers import auth, book
from database import Base, engine


Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(auth.router)
app.include_router(book.router)
