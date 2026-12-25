# Off-Road Gear Tracker API (`flask_factory_skeleton`)

Note: This project follows a feature-branch workflow; `main` stays clean.

## Setup

1. Clone the repository:

    git clone https://github.com/TeresaMarieRucker/flask_factory_skeleton.git
    cd flask_factory_skeleton

2. Create and activate a virtual environment:

    python3 -m venv .venv
    source .venv/bin/activate

3. Install dependencies:

    pip install -r requirements.txt

4. Copy `.env.example` to `.env` and fill in your local values (see Environment Variables below).

5. Run the app:

    export FLASK_APP=flask_factory_skeleton:create_app
    flask run

## Environment Variables

Copy `.env.example` to `.env` (never commit `.env`). The app expects the following variables:

- `APP_ENV=development` — selects the config class (`development`, `testing`, or `production`)
- `APP_NAME="Off-Road Gear Tracker (DEV)"` — display name for the running app
- `DATABASE_URL=` — database connection URI (leave empty in development to fall back to `sqlite:///dev.db`)
- `JWT_SECRET=replace-with-a-long-random-secret` — secret key used for signing JWTs

## Migrations

Database migrations are managed with Flask-Migrate. No models or migrations exist yet in this skeleton. Once models are added, migrations will be run with:

    export FLASK_APP=flask_factory_skeleton:create_app
    flask db init
    flask db migrate -m "Initial migration"
    flask db upgrade
