from flask import Flask, jsonify, render_template, request, redirect
from dotenv import load_dotenv
from pymongo import MongoClient
import json
import os

load_dotenv()

app = Flask(__name__)

MONGO_URI = os.getenv("MONGO_URI")


@app.route("/api")
def api():
    with open("backend/data.json") as file:
        data = json.load(file)
    return jsonify(data)


@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        formdata = request.form.to_dict()
        try:
            client = MongoClient(MONGO_URI)
            collection = client.test["flask-assignment"]
            collection.insert_one(formdata)
            return redirect("/success")
        except Exception as error:
            return render_template("index.html", error=str(error), formdata=formdata)

    return render_template("index.html")


@app.route("/success")
def success():
    return render_template("success.html")


@app.route("/todo")
def todo():
    return render_template("todo.html")


@app.route("/submittodoitem", methods=["POST"])
def submit_todo_item():
    formdata = request.form.to_dict()
    try:
        client = MongoClient(MONGO_URI)
        collection = client.test["flask-assignment"]
        collection.insert_one(formdata)
        return redirect("/success")
    except Exception as error:
        return render_template("todo.html", error=str(error), formdata=formdata)


if __name__ == "__main__":
    app.run(debug=True)
