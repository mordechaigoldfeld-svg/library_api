from fastapi import APIRouter,HTTPException
from log_config import logger
from database.member import MemeberRepository
from database.db_connection import DatabaseManager
from schemas.member_schema import MemberCreate




router=APIRouter(prefix="/members",tags=["members"])

db=DatabaseManager()
repo=MemeberRepository(db)



@router.get("/")
def get_members():
    logger.info("trying to get all members")
    get_all= repo.get_all_members()
    if get_all ==[]:
        raise HTTPException(status_code=400,detail="empty table")
    return get_all



@router.get("/{id}")
def get_member_id(id:int):
    logger.info(f"trying to get member id:{id}")
    member=repo.get_member_by_id(id)
    if not member:
        logger.warning(f"{id} not found")
        raise HTTPException(status_code=404,detail=f"{id}: not found")
    logger.info(f"{id} success get")
    return member





@router.post("/")
def create_member(body:MemberCreate):
    create=repo.create_member(body)
    if create >=1:
        logger.info("succces created")
        return {"success":"created"}
    logger.warning("error not created")
    raise HTTPException(status_code=422,detail="error not created")
        
    
@router.put("/{id}")
def update_by_id(body:MemberCreate,id:int):
    logger.info(f"trying to update member:{id}")
    update=repo.update_member(body,id)
    if update:
        logger.info(f"success updated id:{id}")   
        return {"succes":"updated"}
    logger.warning(f"id:{id} not found")
    raise HTTPException(status_code=404,detail=f"id:{id} not found") 




@router.patch("/{id}/desactivate")
def desac_member(id:int):
    result_dict,succes=repo.desactive_member(id)
    if not succes:
        if result_dict.get("error")=="id not found":
            raise HTTPException(status_code=404,detail="id not found")
        raise HTTPException(status_code=400,detail="the member alrredy desactive")
    return result_dict




@router.patch("/{id}/activate")
def activ_member(id:int):
    result_dict,success=repo.active_member(id)
    if not success:
        if result_dict.get("error")=="id not found":
            raise HTTPException(status_code=404,detail="id not found")
        logger.warning("member alrredy actived")
        raise HTTPException(status_code=400,detail="member alrredy actived")
    return result_dict
