from pydantic import Field, BaseModel

class ModelSchema(BaseModel):
    name: str = Field(min_length=4)
    ...

class AnotherModelSchema(ModelSchema):
    ...
