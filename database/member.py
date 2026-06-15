from log_config import logger
from schemas.member_schema import MemberCreate
from database.db_connection import DatabaseManager




class MemeberRepository:
    def __init__(self,database:DatabaseManager):
        self.db=database
    def get_all_members(self):
        connection=self.db.get_connection()
        cursor=connection.cursor(dictionary=True)
        cursor.execute("select * from members;")
        return cursor.fetchall()
    
    
    def get_member_by_id(self,id:int):
        connection=self.db.get_connection()
        cursor=connection.cursor(dictionary=True)
        cursor.execute("select * from members where id=%s;",(id,))
        return cursor.fetchall()    
    
    
    def create_member(self,member_data:MemberCreate):
        connection=self.db.get_connection()
        cursor=connection.cursor(dictionary=True)
        cursor.execute("insert into members(name,email) values (%s,%s);",(member_data.name,member_data.email))
        connection.commit()
        return cursor.rowcount
    
    
    def update_member(self,member_data:MemberCreate,id):
        connection=self.db.get_connection()
        cursor=connection.cursor(dictionary=True)
        cursor.execute("update members set name=%s , email=%s where id=%s;",(member_data.name , member_data.email, id))
        connection.commit()
        return cursor.rowcount
    
    
    def active_member(self,id):
        connection=self.db.get_connection()
        cursor=connection.cursor(dictionary=True)
        cursor.execute("select is_active from members where id=%s;",(id,))
        result=cursor.fetchall()
        if  result:
            active=bool(result[0]["is_active"])
            if not active:
                cursor.execute("update members set is_active=True where id =%s;",(id,))
                connection.commit()
                logger.info(f"{id}:success activate")
                return {"succes":"activate"},1
            else:
                logger.warning(f"id:{id} alrredy active")
                return {"error":"id alrredy active"},0
         
        logger.warning(f"id:{id} not found")
        return{"error":"id not found"},0
                
                
    def count_active_members(self):
        self.db.get_connection()
        cursor=self.db.connection.cursor(dictionary=True)
        cursor.execute("select count(*) as active_members from members where is_active=1;")
        total=cursor.fetchone()
        self.db.disconect()
        
        return total
                
            
       
    
    

    def desactive_member(self,id:int):
        connection=self.db.get_connection()
        cursor=connection.cursor(dictionary=True)
        cursor.execute("select is_active from members where id=%s;",(id,))
        result=cursor.fetchall()
        if  result:
            active=bool(result[0]["is_active"])
            if active:
                cursor.execute("update members set is_active=False where id =%s;",(id,))
                connection.commit()
                logger.info(f"{id}:succes desactivate")
                return {"succes":"desactivate"},1
            else:
                logger.warning(f"id:{id} alrredy desactive")
                return{"error":"id alrredy desactivate"},0
            
        logger.warning(f"id:{id} not found")    
        return {"error":"id not found"},0   
            
    
    
    def top_member(self):
        self.db.get_connection()
        cursor=self.db.connection.cursor(dictionary=True)
        cursor.execute("select id as member_id, total_borrows as borrowed from members order by total_borrows desc limit 1")
        return cursor.fetchone()        