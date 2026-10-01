from flask import Flask, jsonify, request
from flask_cors import CORS
import mysql.connector
from db import db

app = Flask(__name__)
CORS(app)

print("DATABASE CONNECTED!")

@app.route("/users", methods=["GET"])
def get_users():
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()
    return jsonify(users)

@app.route("/users", methods=["POST"])
def create_user():
    data = request.get_json()
    if not data or "name" not in data or "email" not in data:
        return jsonify({"message":"Name and email both required!"}), 400
    if "@" not in data["email"]:
        return jsonify({"message":"Invalid Email!"}), 400
    
    cursor = db.cursor()
    sql = "INSERT INTO users (name, email) VALUES (%s, %s)"
    values = (data["name"], data["email"])
    try:
        cursor.execute(sql, values)
        db.commit()
    except mysql.connector.Error as err:
        if err.errno == 1062:
            return jsonify({"message":"User already exists!"}), 409
        return jsonify({"message":"Database error!"}), 500
            
    return jsonify({"message" : "User created successfully!"})


@app.route("/users/<int:user_id>", methods=["DELETE"])
def delete_user(user_id):
    cursor = db.cursor()
    sql = "DELETE FROM users WHERE id = %s"
    cursor.execute(sql, (user_id,))
    if cursor.rowcount == 0:
        return jsonify({"message":"User not found!"}), 404
    db.commit()
    return jsonify({"message":"User deleted successfully!"})

@app.route("/users/<int:user_id>", methods=["GET"])
def get_user(user_id):
    cursor = db.cursor(dictionary=True)
    sql = "SELECT * FROM users WHERE id = %s"
    cursor.execute(sql,(user_id,))
    user = cursor.fetchone()
    if user is None :
        return jsonify({"message" : "User not found!"}), 404
    
    return jsonify(user)

@app.route("/users/<int:user_id>", methods=["PUT"])
def update_user(user_id):
    data = request.get_json()
    if not data or "name" not in data or "email" not in data:
        return jsonify({"message":"Name and email both required!"}),400 
    if "@" not in data["email"]:
        return jsonify({"message":"Invalid Email"}), 400
    sql = "UPDATE users SET name = %s, email = %s WHERE id = %s"
    values = (data["name"], data["email"], user_id)
    cursor = db.cursor()
    try:
        cursor.execute(sql,values)
        if cursor.rowcount == 0:
            return jsonify({"message":"User not found!"}), 404
        db.commit()   
    except mysql.connector.Error as err:
        if err.errno == 1062:
            return jsonify({"message":"Email already exists!"}), 409
        return jsonify({"message":"Database Error!"}), 500
    
    return jsonify({"message":"User updated succesfully!"})
    
    
if __name__ == "__main__":
    app.run(debug=True)