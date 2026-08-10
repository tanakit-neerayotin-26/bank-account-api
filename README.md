# Bank Account API

A simple CRUD REST API built with FastAPI and SQLite, for managing bank accounts.

## Features
- Create, read, update, and delete bank accounts
- Data persisted in a SQLite database
- Input validation via Pydantic

## Endpoints
- `GET /accounts` — list all accounts
- `GET /accounts/{id}` — get one account
- `POST /accounts` — create a new account
- `PUT /accounts/{id}` — update an account
- `DELETE /accounts/{id}` — delete an account

## Running locally
1. `python -m venv venv`
2. `venv\Scripts\activate`
3. `pip install -r requirements.txt`
4. `uvicorn main:app --reload`
