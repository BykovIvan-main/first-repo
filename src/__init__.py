from flask import Flask
from .config import AnotherConfig

def create_app(config=AnotherConfig) -> Flask:
    app = Flask(__name__)
    app.config.from_object(config)

    ...

    return app