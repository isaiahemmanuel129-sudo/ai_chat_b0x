from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import (
    HumanMessage,
    AIMessage,
    SystemMessage
)

load_dotenv()

app = Flask(__name__)

model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash"
)

# Store chat history temporarily in memory
chat_history = []


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()

    if not data or "message" not in data:
        return jsonify({"error": "No message received"}), 400

    user_message = data["message"]

    messages = [
        SystemMessage(content="You are a helpful AI assistant.")
    ]

    # Add previous conversation
    for item in chat_history:
        if item["role"] == "user":
            messages.append(HumanMessage(content=item["message"]))
        else:
            messages.append(AIMessage(content=item["message"]))

    # Current message
    messages.append(HumanMessage(content=user_message))

    # Gemini response
    response = model.invoke(messages)

    # Save in memory
    chat_history.append({
        "role": "user",
        "message": user_message
    })

    chat_history.append({
        "role": "assistant",
        "message": response.content
    })

    return jsonify({
        "reply": response.content
    })


@app.route("/history")
def history():
    return jsonify(chat_history)


@app.route("/clear", methods=["DELETE"])
def clear():
    chat_history.clear()

    return jsonify({
        "message": "History Cleared"
    })


if __name__ == "__main__":
    app.run(debug=True)