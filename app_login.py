from flask import *

app = Flask(__name__)

@app.route("/error")
def error():
    return render_template("app_error.html")

@app.route("/app_login", methods=["GET","POST"])
def login():
    if request.method == "GET":
        return render_template("app_login.html")
    elif request.method == "POST":
         name = request.form["nm"]
         ps = request.form["pswd"]
         print(ps)

         if ps == "jtp":
             res = make_response(render_template("app_success.html"))
             res.set_cookie('Name',name)
             return res
         else:
             return render_template("app_error.html")

@app.route("/profile")
def profile():
    val = request.cookies.get("Name")  
    return render_template("app_view_profile.html", nm=val)

if __name__ == '__main__':
    app.run(debug=True)