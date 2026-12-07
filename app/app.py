"""HTTP-сервис для упражнения по CI."""
from flask import Flask, jsonify


def create_app():
    """Создать экземпляр приложения."""
    application = Flask(__name__)

    @application.get("/health")
    def health():
        """Проверить работоспособность процесса."""
        return jsonify(status="ok")

    @application.get("/")
    def index():
        """Вернуть состояние и версию приложения."""
        return jsonify(service="devops-ci-app", version="1.1.0-Bakhmetev", status="running")

    return application


app = create_app()
