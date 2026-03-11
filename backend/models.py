from pydantic import BaseModel, constr

class User(BaseModel):
    username: constr(min_length=3, max_length=50)
    # rest of the model content