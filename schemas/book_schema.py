from pydantic import BaseModel,Field



class bookCreate(BaseModel):
    title:str=Field(max_length=50)
    author:str=Field(max_length=50)
    genre:str
    
    

class bookUpdate(BaseModel):
    pass