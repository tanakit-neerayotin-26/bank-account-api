from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import sqlite3


app = FastAPI()


def get_db_connection():
    conn = sqlite3.connect("bank.db")
    conn.row_factory = sqlite3.Row
    return conn

conn = sqlite3.connect("bank.db")
cursor = conn.cursor()
cursor.execute("""

    CREATE TABLE IF NOT EXISTS accounts (
    
    id INTEGER PRIMARY KEY,
    owner TEXT,
    balance INTEGER
    
    )

""")

conn.commit()



@app.get("/accounts")
def get_accounts():
    conn = get_db_connection()
    accounts = conn.execute("SELECT * FROM accounts").fetchall()
    conn.close()
    return [dict(row) for row in accounts]


class AccountCreate(BaseModel):
    owner : str
    balance : int


@app.post("/accounts")
def create_account(account:AccountCreate):
     conn = get_db_connection()
     cursor = conn.execute(
         "INSERT INTO accounts (owner, balance) VALUES (?,?)",
           (account.owner, account.balance)
           )
     conn.commit()
     new_id = cursor.lastrowid
     conn.close()
     return {"id": new_id, "owner": account.owner, "balance": account.balance}



@app.delete("/accounts/{account_id}")
def delete_account(account_id :int):
     conn = get_db_connection()
     account = conn.execute("SELECT * FROM accounts WHERE id = ?", (account_id,)).fetchone()
     
     if account is None:
         conn.close()
         raise HTTPException(status_code=404, detail="Account not found")
     
     account = conn.execute(" DELETE FROM accounts WHERE id = ? ", (account_id,))
     conn.commit()
     conn.close()
     return{"message": "Account deleted"}



@app.get("/accounts/{account_id}")
def get_account(account_id:int):
    conn = get_db_connection()
    account = conn.execute("SELECT * FROM accounts WHERE id = ?", (account_id,)).fetchone()
    conn.close()

    if account is None:
        raise HTTPException(status_code=404, detail="Account not found")
   
    return dict(account)


class AccountUpdate(BaseModel):
    owner : str
    balance : int

@app.put("/accounts/{account_id}")
def update_account(account_id : int, account : AccountUpdate):
  conn = get_db_connection()
  existing = conn.execute("SELECT * FROM accounts WHERE id = ?", (account_id,)).fetchone()     
  if existing is None:
        conn.close()
        raise HTTPException(status_code=404, detail="Account not found")
  conn.execute("UPDATE accounts SET owner = ?, balance = ? WHERE id = ?",(account.owner, account.balance, account_id))
  conn.commit()
  conn.close()
  return {"id": account_id, "owner": account.owner, "balance": account.balance}
