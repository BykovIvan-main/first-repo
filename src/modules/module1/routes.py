from flask import Blueprint
from flask_pydantic import validate
from .schemas import ModelSchema
from . import services

bp = Blueprint("model", __name__, url_prefix='...')

@bp.post('/')
@validate()
def create_model(body: ModelSchema):
    model = services.register_model(name=body.name)
    return model, 201

