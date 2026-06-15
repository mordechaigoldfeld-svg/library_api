# from database.db_connection import DatabaseManager,create_tables
# from database.book_db import repository_books
# from schemas.book_schema import bookCreate
# from log_config import logger
# from database.member import MemeberRepository




# db=DatabaseManager()    
# a=repository_books(db)
# m=MemeberRepository(db)
# # print(a.get_all_books())
# body={"title": "the world", "author": "simon", "genre": "Fiction"}
# book_body=bookCreate(**body)
# a.create_new_book(book_body)

# if m.get_member_by_id(4):
#     print(a.avliable_to_borrow(4))
# else:
#     print("not found")    

# b= a.get_book_by_id(74)
# if not b:
#     print("not found")
# else:
#     print(b[0]["is_avaliable"])

# print(a.resume_borrow(1,1))




from fastapi import FastAPI
from routes.book_routes import router as book_router
from routes.report_routes import router as reports_rauter
from routes.member_routes import router as member_router
from log_config import logger

app=FastAPI()


app.include_router(book_router)
app.include_router(reports_rauter)
app.include_router(member_router)
