from flask import Flask, render_template, request, redirect, session

app = Flask(__name__)
app.secret_key = "clave_super_secreta"  

usuarios = []  



@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        usuario = request.form["usuario"]
        password = request.form["password"]

       
        if usuario == "admin" and password == "admin123":
            session["logueado"] = True
            return redirect("/")
        else:
            return render_template("login.html", error="Credenciales incorrectas")

    return render_template("login.html")



def login_requerido():
    if "logueado" not in session:
        return False
    return True




@app.route("/")
def index():
    if not login_requerido():
        return redirect("/login")
    return render_template("index.html", usuarios=usuarios)

@app.route("/crear", methods=["POST"])
def crear():
    if not login_requerido():
        return redirect("/login")

    nombre = request.form["nombre"]
    email = request.form["email"]

    usuarios.append({"nombre": nombre, "email": email})
    return redirect("/")

@app.route("/eliminar/<int:index>")
def eliminar(index):
    if not login_requerido():
        return redirect("/login")

    usuarios.pop(index)
    return redirect("/")

@app.route("/editar/<int:index>", methods=["POST"])
def editar(index):
    if not login_requerido():
        return redirect("/login")

    nombre = request.form["nombre"]
    email = request.form["email"]

    usuarios[index]["nombre"] = nombre
    usuarios[index]["email"] = email

    return redirect("/")



@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")


if __name__ == "__main__":
    app.run(debug=True)
