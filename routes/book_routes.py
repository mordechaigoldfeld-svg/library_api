from fastapi import APIRouter,HTTPException
from database.book_db import repository_books
from schemas.book_schema import bookCreate
from database.db_connection import DatabaseManager
from log_config import logger



router=APIRouter(prefix="/books",tags=["books"])
db=DatabaseManager()
repo=repository_books(db)

@router.get("/")
def get_all_books():
    return repo.get_all_books()



@router.get("/{id}")
def get_by_id(id):
    logger.info(f"trying to get id:{id}")
    get= repo.get_book_by_id(id)
    if not get:
        logger.warning(f"id:{id} not found")
        raise HTTPException(status_code=404,detail="id not found")
    logger.info("succes get")
    return get    



@router.post("/")
def create_book(body:bookCreate):
    create= repo.create_new_book(body)
    if create>=1:
        logger.info("succes create")
        return{"success":"create"}
    logger.warning("error not created")
    raise HTTPException(status_code=422,detail="error check your sintax")



@router.put("/{id}")
def update_book_by_id(body:bookCreate,id:int):
    update= repo.update_book(body,id)
    if update >=1:
        logger.info(f"success updated id:{id}")
        return {"succes":"updated"}
    logger.warning(f"id:{id} not found or no chenges")
    raise HTTPException(status_code=404,detail=f"id:{id} not found")


@router.patch("/{id}/return/{member_id}")
def return_book(id:int,member_id:int):
    result_dict,success = repo.set_avaliable(id,member_id,val="return")
    if not success:
        if result_dict.get("error")=="Book not found":
            raise HTTPException(status_code=404,detail="book not found")
        
        raise HTTPException(status_code=400,detail="you cannot return because the book ois not borrwed")
    return result_dict 
    


@router.patch("/{id}/borrow/{member_id}")
def borrow_book(id:int,member_id:int):
    result_dict,success = repo.set_avaliable(id,member_id,val="borrow")
    if not success:
        if result_dict.get("error")=="Book not found":
            raise HTTPException(status_code=404,detail="book not found")
        
        raise HTTPException(status_code=400,detail="book alrredy borred")
    
    return result_dict