# Веб-калькулятор

Flask + SQLite, тесты на pytest, Docker, CI/CD в GitHub Actions.

## Запуск

    docker compose up --build        # http://localhost

Без Docker:

    pip install -r requirements-dev.txt
    pytest
    python app.py                    # http://localhost:5000

## CI/CD

1. При каждом push и pull request запускаются тесты.
2. После успешных тестов в `main` образ публикуется в `ghcr.io`.
3. Если переменная `DEPLOY_ENABLED` равна `true`, приложение обновляется на сервере.

Для развёртывания нужны Docker с Compose на сервере и секреты `SSH_HOST`, `SSH_USER`, `SSH_KEY`.
Пакет в GHCR должен быть публичным (или на сервере выполнен `docker login ghcr.io`).

## Доработки

1. История вычислений в базе данных (ветка `feature/history`).
2. Степень и остаток от деления (ветка `feature/operations`).
3. Кнопка очистки истории.
