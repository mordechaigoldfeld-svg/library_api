from pydantic import BaseModel,Field




class MemberCreate(BaseModel):
    name:str=Field(max_length=50)
    email:str