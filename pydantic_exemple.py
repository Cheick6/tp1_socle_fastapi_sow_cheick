from pydantic import BaseModel, Field
##field permet de définir les contraintes de validations
class UserModelCreate(BaseModel):
    login: str = Field(min_length=3)
    age: int = Field(gt=0, lt=120)

class UserModel(BaseModel):
    id: int = Field(gt=0)
    login: str = Field(min_length=3)
    age: int = Field(gt=0, lt=120)


