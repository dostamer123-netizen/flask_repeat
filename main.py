from flask import *
import DB

app=Flask('server')
app.secret_key="secret"
@app.route("/")
def page():
           return redirect("/login")
@app.route("/login",methods=["POST","GET"])
def login_page():
           if(request.method == "POST"):
                      login=request.form.get("login")
                      password=request.form.get("password")
                      if(DB.check(login,password) != []):
                                 session["login"]=login
                                 session["Is_Login"]=True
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
           if not session.get("Is_Login"):
                      return redirect("/login")
           if(request.method == "POST"):
                      name_rashet=request.form.get("n_rashet")
                      sum_rashet=request.form.get("sum")
                      login_rashet = session.get("login")
                      DB.add_rashet(name_rashet,sum_rashet,login_rashet)
                      return redirect("/main")
           login=session.get("login")
           data = DB.get_rashet(login)
           return render_template("main.html",ras=data)
app.run(debug=True,port=2205,host=("0.0.0.0"))
