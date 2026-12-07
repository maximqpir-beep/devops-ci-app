# devops-ci-app

Учебное Flask-приложение. /health возвращает status=ok, / — версию.

Проверки: python -m pylint app --score=no и python -m pytest -q.
GitHub Actions собирает образ, тестирует запуск и публикует его из main в GHCR.
