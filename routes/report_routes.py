from fastapi import APIRouter
from database.db_connection import DatabaseManager
from log_config import logger
from database.book_db import repository_books
from database.member import MemeberRepository



router = APIRouter(prefix="/reports",tags=["reports"])



db=DatabaseManager()
repo=repository_books(db)
mrepo=MemeberRepository(db)


@router.get("/sumary")
def get_sumary():
    lis= repo.count_available_books(),repo.count_borrowed_books(),repo.count_total_books(),mrepo.count_active_members()
    new_milon={}
    for i in lis:
        for key,value in i.items():
            new_milon[key]=value
        
    return new_milon
    



@router.get("/books-by-genre")
def get_books_genre():
    return repo.count_genre()


@router.get("/top-member")
def get_top_member():
    return mrepo.top_member()


