from flask import Flask, render_template, request, jsonify, session
from chat_engine import ChatEngine
from document_processor import DocumentProcessor
import os
import uuid

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "vrinda-secret-key")

chat_engine = ChatEngine()
doc_processor = DocumentProcessor()

@app.route("/")
def index():
    if "session_id" not in session:
        session["session_id"] = str(uuid.uuid4())
    return render_template("index.html")

@app.route("/upload", methods=["POST"])
def upload():
    if "file" not in request.files:
        return jsonify({"error": "No file provided"}), 400
    file = request.files["file"]
    if file.filename == "":
        return jsonify({"error": "No file selected"}), 400
    allowed = {"pdf", "docx", "txt"}
    ext = file.filename.rsplit(".", 1)[-1].lower()
    if ext not in allowed:
        return jsonify({"error": f"File type .{ext} not supported"}), 400
    save_path = os.path.join("uploads", file.filename)
    file.save(save_path)
    result = doc_processor.process(save_path)
    session["doc_ready"] = True
    session["doc_name"] = file.filename
    return jsonify({"message": f"'{file.filename}' processed successfully.", "chunks": result["chunks"]})

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    query = data.get("query", "").strip()
    if not query:
        return jsonify({"error": "Empty query"}), 400
    if not session.get("doc_ready"):
        return jsonify({"answer": "Please upload a document first before asking questions."})
    answer = chat_engine.answer(query, session_id=session.get("session_id"))
    return jsonify({"answer": answer, "source": session.get("doc_name", "document")})

@app.route("/reset", methods=["POST"])
def reset():
    session.clear()
    chat_engine.clear_history()
    return jsonify({"message": "Session reset successfully."})

if __name__ == "__main__":
    app.run(debug=True)
