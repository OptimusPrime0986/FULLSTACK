from flask import Flask, jsonify, request
from flask_cors import CORS
from routes.user_routes import user_bp

app = Flask(__name__)
CORS(app)
app.register_blueprint(user_bp)

@app.errorhandler(404)
def not_found(error):
    return jsonify({"message":"Route not found!"}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({"message":"Internal server error!"}), 500



print("DATABASE CONNECTED!")


if __name__ == "__main__":
    app.run(debug=True)