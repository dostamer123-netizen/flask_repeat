from flask import *
import DB

app=Flask('server')
app.secret_key="secret"
@app.route("/login",methods=["POST","GET"])
def login_page():
           if(request.method == "POST"):
                      login=request.form.get("login")
                      password=request.form.get("password")
                      if(DB.check(login,password) != []):
                                 return redirect("/main")
                      else:
                                 return render_template("login.html")
           return render_template("login.html")
@app.route("/register",methods=["POST","GET"])
def register_page():
           if(request.method == "POST"):
                      login=request.form.get("login")
                      password=request.form.get("password")
                      if(DB.check_register(login) == []):
                                 DB.add(login,password)
                                 return redirect("/login")
                      else:
                                 return redirect("/login")
           return render_template("register.html")
@app.route("/main",methods=["POST","GET"])
def main_page():
           return ""
app.run(debug=True,port=2205,host=("0.0.0.0"))
