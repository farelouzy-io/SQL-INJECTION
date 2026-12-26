from flask import Flask, request, jsonify, render_template_string
import sqlite3
import os

app = Flask(__name__)

DB = "lab.db"

# =========================
# DATABASE
# =========================

def connect_db():
    return sqlite3.connect(DB)

def init_db():
    db = connect_db()
    cur = db.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            password TEXT NOT NULL,
            role TEXT NOT NULL
        )
    """)

    cur.execute("SELECT COUNT(*) FROM users")

    if cur.fetchone()[0] == 0:
        cur.executemany("""
            INSERT INTO users (username, password, role)
            VALUES (?, ?, ?)
        """, [
            ("Admin", "Admin123", "Administrator"),
            ("Nebula", "NebulaD123", "User"),
            ("Guest", "Guest321", "Guest")
        ])

    db.commit()
    db.close()


# =========================
# FRONTEND
# =========================

HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="theme-color" content="#101820">
<title>Nusantara University | Secure Access</title>
<style>
*{box-sizing:border-box}
:root{--gold:#c9a96e;--ink:#17212b}
html,body{margin:0;min-height:100%;font-family:Arial,Helvetica,sans-serif}
body{
 min-height:100vh;display:flex;align-items:center;justify-content:center;
 padding:28px 18px;color:#fff;position:relative;overflow-x:hidden;
 background:
 linear-gradient(115deg,rgba(8,18,27,.88),rgba(12,25,36,.68)),
 url("https://images.unsplash.com/photo-1562774053-701939374585?auto=format&fit=crop&w=2000&q=85")
 center/cover fixed;
}
body:before{content:"";position:fixed;inset:0;pointer-events:none;
 background:linear-gradient(0deg,rgba(5,13,20,.35),transparent 55%)}
.shell{position:relative;width:100%;max-width:430px}
.brand{text-align:center;margin-bottom:26px}
.seal{
 width:66px;height:66px;border:1px solid rgba(218,190,135,.8);
 border-radius:50%;display:grid;place-items:center;margin:0 auto 14px;
 color:var(--gold);font-family:Georgia,serif;font-size:25px;
 background:rgba(9,20,29,.35);box-shadow:0 8px 30px #0003
}
.brand h1{font-family:Georgia,serif;font-size:19px;letter-spacing:2px;
 font-weight:500;margin:0 0 7px}
.brand p{font-size:10px;letter-spacing:2.2px;color:#d4d9dc;margin:0}
.login-card{
 background:rgba(250,250,248,.97);color:#202a32;border-radius:5px;
 padding:34px 32px 30px;box-shadow:0 24px 80px #0005;
 border-top:3px solid var(--gold)
}
.eyebrow{font-size:10px;letter-spacing:2px;color:#92764b;font-weight:700}
h2{font-family:Georgia,serif;font-weight:500;font-size:26px;margin:10px 0 7px}
.subtitle{font-size:12px;color:#68727a;line-height:1.6;margin:0 0 25px}
label{display:block;font-size:11px;font-weight:700;color:#45515a;margin:17px 0 8px}
input{
 width:100%;height:47px;padding:0 13px;border:1px solid #d7dce0;
 border-radius:3px;background:#fff;color:#17212b;font-size:14px;outline:none
}
input:focus{border-color:#a88a59;box-shadow:0 0 0 3px #c9a96e22}
button{
 width:100%;height:48px;margin-top:23px;border:0;border-radius:3px;
 background:#243746;color:#fff;font-size:11px;font-weight:700;
 letter-spacing:1.8px;cursor:pointer
}
button:active{transform:translateY(1px)}
button:disabled{opacity:.65;cursor:wait}
.notice{display:none;margin-top:17px;padding:12px;border-radius:3px;
 background:#f1eee8;color:#34414a;font-size:12px;line-height:1.6;
 overflow-wrap:anywhere}
.notice.show{display:block}
.notice.error{background:#f8e9e6;color:#8c3026}
.notice.success{background:#e8f1e9;color:#245b35}
.foot{text-align:center;color:#e0e5e8;font-size:10px;line-height:1.8;
 letter-spacing:.5px;margin-top:20px;text-shadow:0 1px 5px #000}
@media(max-width:420px){
 .login-card{padding:29px 23px 25px}
 .brand h1{font-size:17px}
}
</style>
</head>
<body>
<main class="shell">
 <header class="brand">
  <div class="seal" aria-hidden="true">NU</div>
  <h1>NUSANTARA UNIVERSITY</h1>
  <p>ACADEMIC INFORMATION SYSTEM</p>
 </header>

 <section class="login-card">
  <div class="eyebrow">PORTAL ACCESS</div>
  <h2>Welcome Back</h2>
  <p class="subtitle">Sign in using your registered institutional account.</p>

  <form id="loginForm">
   <label for="username">USERNAME / STUDENT ID</label>
   <input id="username" name="username" type="text"
    placeholder="Enter your username or ID" autocomplete="username" required>

   <label for="password">PASSWORD</label>
   <input id="password" name="password" type="password"
    placeholder="Enter your password" autocomplete="current-password" required>

   <button id="submitBtn" type="submit">SIGN IN</button>
  </form>
  <div class="notice" id="notice" role="status" aria-live="polite"></div>
 </section>

 <footer class="foot">
  NUSANTARA UNIVERSITY · DEMONSTRATION PORTAL<br>
  LOCAL SECURITY TESTING ENVIRONMENT
 </footer>
</main>

<script>
const form=document.getElementById("loginForm");
const notice=document.getElementById("notice");
const button=document.getElementById("submitBtn");

form.addEventListener("submit",async function(event){
 event.preventDefault();
 notice.className="notice show";
 notice.textContent="Authenticating...";
 button.disabled=true;

 try{
  const response=await fetch("/api/test",{
   method:"POST",
   headers:{"Content-Type":"application/json"},
   body:JSON.stringify({
    mode:"vulnerable",
    username:document.getElementById("username").value,
    password:document.getElementById("password").value
   })
  });
  const data=await response.json();

  if(data.status==="SUCCESS"){
   notice.className="notice show success";
   notice.textContent="Sign in successful. Welcome, "+
    data.users.map(user=>user.username).join(", ")+".";
  }else{
   notice.className="notice show error";
   notice.textContent=data.status==="SQL ERROR"
    ?"Authentication could not be processed: "+data.error
    :"Invalid username or password.";
  }
 }catch(error){
  notice.className="notice show error";
  notice.textContent="Connection error. Please try again.";
 }finally{
  button.disabled=false;
 }
});
</script>
</body>
</html>
"""


# =========================
# MAIN WEBSITE
# =========================

@app.route("/")
def home():
    return render_template_string(HTML)


# =========================
# SQL INJECTION ENGINE
# =========================

@app.route("/api/test", methods=["POST"])
def test_sql():

    data = request.get_json(silent=True) or {}

    mode = data.get("mode", "vulnerable")
    username = str(data.get("username", ""))[:500]
    password = str(data.get("password", ""))[:500]

    if mode not in ("vulnerable", "secure"):
        return jsonify({
            "status": "ERROR",
            "message": "Invalid testing mode",
            "query": "",
            "users": []
        }), 400

    db = connect_db()
    db.row_factory = sqlite3.Row

    try:
        cur = db.cursor()

        if mode == "vulnerable":

            # INTENTIONALLY VULNERABLE
            sql = (
                "SELECT id, username, role FROM users "
                f"WHERE username = '{username}' "
                f"AND password = '{password}'"
            )

            cur.execute(sql)

        else:

            # SECURE PARAMETERIZED QUERY
            sql = (
                "SELECT id, username, role FROM users "
                "WHERE username = ? AND password = ?"
            )

            cur.execute(sql, (username, password))

        rows = [dict(row) for row in cur.fetchall()]

        if rows:
            status = "SUCCESS"
            message = "Authentication successful."
        else:
            status = "FAILED"
            message = "Invalid username or password."

        return jsonify({
            "status": status,
            "message": message,
            "query": sql,
            "users": rows,
            "error": None
        })

    except sqlite3.Error as e:

        return jsonify({
            "status": "SQL ERROR",
            "message": "Database rejected the query.",
            "query": sql if mode == "vulnerable" else
                     "Parameterized SQL query",
            "users": [],
            "error": str(e)
        })

    finally:
        db.close()


# =========================
# DATABASE VIEWER
# =========================

@app.route("/api/users")
def get_users():

    db = connect_db()
    db.row_factory = sqlite3.Row

    cur = db.cursor()

    cur.execute("""
        SELECT id, username, role
        FROM users
        ORDER BY id
    """)

    users = [dict(row) for row in cur.fetchall()]

    db.close()

    return jsonify(users)


# =========================
# RESET DATABASE
# =========================

@app.route("/api/reset", methods=["POST"])
def reset_database():

    if os.path.exists(DB):
        os.remove(DB)

    init_db()

    return jsonify({
        "status": "SUCCESS",
        "message": "Database successfully reset."
    })


# =========================
# START APPLICATION
# =========================

if __name__ == "__main__":

    init_db()

    print("=" * 45)
    print("       SQL INJECTION LAB")
    print("=" * 45)
    print("Server: http://127.0.0.1:5000")
    print("Database: SQLite")
    print("Backend: Python / Flask")
    print("=" * 45)

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )
