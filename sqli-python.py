from flask import Flask, request
import sqlite3

app = Flask(__name__)

# ⚠️ Insecure: Hardcoded secret
SECRET_KEY = "myhardcodedsecret"

@app.route("/user")
def get_user():
    username = request.args.get("name")
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    # Insecure: SQL Injection possible
    query = "SELECT * FROM users WHERE name = '" + username + "';"
    cursor.execute(query)
    result = cursor.fetchall()
    conn.close()
    return str(result)

if __name__ == "__main__":
    app.run(debug=True)
