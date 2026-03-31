import os
import secrets
from flask import Flask, render_template, session, redirect, request, url_for, jsonify
from auth_helper import build_auth_url, get_token_from_code, get_token_from_cache
from graph_helper import get_current_user, get_chats, get_messages, send_message
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", secrets.token_hex(24))

@app.route("/")
def index():
    token = session.get("access_token")
    if not token:
        return render_template("login.html")
    return redirect(url_for("dashboard"))

@app.route("/dashboard")
def dashboard():
    token = session.get("access_token")
    if not token:
        return redirect(url_for("login"))
    
    user = get_current_user(token)
    chats = get_chats(token)
    return render_template("dashboard.html", user=user, chats=chats)

@app.route("/chat-widget")
def chat_widget():
    token = session.get("access_token")
    if not token:
        return "Unauthorized", 401
    
    chats = get_chats(token)
    return render_template("chat_list.html", chats=chats)

@app.route("/login")
def login():
    auth_url = build_auth_url()
    return redirect(auth_url)

@app.route("/callback")
def callback():
    code = request.args.get("code")
    if not code:
        return "Authentication Failed: No code received", 400
    
    token_response = get_token_from_code(code)
    if "access_token" in token_response:
        session["access_token"] = token_response["access_token"]
        session["user_claims"] = token_response.get("id_token_claims")
        return redirect(url_for("index"))
    
    return f"Authentication Failed: {token_response.get('error_description', 'Unknown error')}", 403

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("index"))

@app.route("/chat/<chat_id>")
def chat_view(chat_id):
    token = session.get("access_token")
    if not token:
        return redirect(url_for("login"))
    
    messages = get_messages(token, chat_id)
    # Reverse messages to show newest at bottom
    messages.reverse()
    
    all_chats = get_chats(token)
    active_chat = next((c for c in all_chats if c["id"] == chat_id), None)
    
    return render_template("chat_messages.html", 
                           messages=messages, 
                           chat_id=chat_id, 
                           all_chats=all_chats,
                           active_chat=active_chat)

@app.route("/chat/<chat_id>/send", methods=["POST"])
def send_chat_message(chat_id):
    token = session.get("access_token")
    content = request.json.get("content")
    if token and content:
        result = send_message(token, chat_id, content)
        return jsonify(result)
    return jsonify({"error": "Missing token or content"}), 400

if __name__ == "__main__":
    app.run(debug=True, port=int(os.getenv("PORT", 5000)))
