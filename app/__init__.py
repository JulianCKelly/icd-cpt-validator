import os
from flask import Flask


def create_app():
    base_dir = os.path.abspath(os.path.dirname(__file__))
    project_root = os.path.abspath(os.path.join(base_dir, ".."))

    app = Flask(
        __name__,
        template_folder=os.path.join(project_root, "templates"),
        static_folder=os.path.join(project_root, "static"),
    )

    app.config["SECRET_KEY"] = "dev-secret-key-change-me"

    from .routes import main
    app.register_blueprint(main)

    return app
