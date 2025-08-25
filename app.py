from flask import Flask, jsonify,request
from database.db import db, init_db
from sqlalchemy import text
from chatbot import process_user_request
app = Flask(__name__)

# Initialize DB from config
init_db(app)

@app.route("/ping")
def ping():
    return jsonify({"message": "Flask is running! 🚀"})

@app.route("/test-db")

def test_db():
    try:
        result = db.session.execute(text("SELECT * from product")).scalar()
        return jsonify({"db_status": "connected", "result": result})
    except Exception as e:
        return jsonify({"db_status": "error", "error": str(e)}), 500

@app.route("/chat", methods=["POST"])
def chat_route():
    data = request.get_json()
    user_input = data.get("message")
    if not user_input:
        return jsonify({"error": "Missing 'message' field"}), 400

    result = process_user_request(user_input)
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)
