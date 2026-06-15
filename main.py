# from database.db_connection import DatabaseManager,create_tables
# from database.book_db import repository_books
# from schemas.book_schema import bookCreate
# from log_config import logger





# db=DatabaseManager()    
# a=repository_books(db)
# # print(a.get_all_books())
# body={"title": "the world", "author": "simon", "genre": "Fiction"}
# book_body=bookCreate(**body)
# a.create_new_book(book_body)





from fastapi import FastAPI
from routes.book_routes import router as book_router
from routes.report_routes import router as reports_rauter
from routes.member_routes import router as member_router
from log_config import logger

app=FastAPI()


app.include_router(book_router)
app.include_router(reports_rauter)
app.include_router(member_router)
