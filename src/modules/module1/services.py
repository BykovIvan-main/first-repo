from . import repository
from .schemas import ModelSchema

def register_model(name: str) -> ModelSchema:
    ...
    created = repository.create(...)
    return ModelSchema(**created)

