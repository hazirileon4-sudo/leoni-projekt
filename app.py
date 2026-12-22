from flask import Flask, render_template, request, redirect, url_for
import mysql.connector


app = Flask(__name__)

#Lidhja e databazes

def get_db():
    return mysql.connector.connect(
        host = "localhost",
        user = "root",
        password ="",
        database="leon-flask"
    )


#Home - Register form

@app.route("/")
def home():
    return render_template("index.html")

#Logjika per ruajtjen e te dhenave

@app.route("/save", methods=["POST"])
def save():
    name = request.form.get("name", "").strip()
    category = request.form.get("category", "").strip()
    price = request.form.get("price", "").strip()
    quanity = request.form.get("quanity", "").strip()

    if not all([name, category, price, quanity]):
        return "Ju lutem mbushni te gjitha fushat", 400

    db = get_db()
    cursor = db.cursor()

    try: 
        sql = """
         INSERT INTO products (name, category,  price, quanity)
         VALUES (%s, %s, %s, %s)
         """

        values = ( name, category, price, quanity)

        cursor.execute(sql, values)
        db.commit()
    finally:
        cursor.close()
        db.close()

    return redirect(url_for("users"))


#view qka i kemi ruajt..vazhdojme te enjten
@app.route("/users")
def users():
    db = get_db()
    cursor = db.cursor(dictionary=True)


    try: 
        cursor.execute("SELECT * FROM products ORDER by id DESC")
        all_users = cursor.fetchall()
    finally:
        cursor.close()
        db.close()

    return render_template("users.html", users=all_users)


@app.route("/delete/<int:products_id>", methods=["POST"])
def delete_user(products_id):

    db = get_db()
    cursor = db.cursor()

    try:
        sql = "DELETE FROM products WHERE id = %s"
        cursor.execute(sql, (products_id,))
        db.commit()
    finally:
        cursor.close()
        db.close()

    return redirect(url_for("users"))




if __name__ == "__main__":
    app.run(debug=True)