from flask import Flask, jsonify
from werkzeug.exceptions import HTTPException

class SpecialError(Exception):
    ...

def register_error_handlers(app: Flask):
    @app.errorhandler(SpecialError)
    def handle_special_error(err: SpecialError):
        return jsonify(...)

    @app.errorhandler(HTTPException)
    def handle_http_error(err: HTTPException):
        return jsonify(...)
    

