import os
import openai
from document_processor import DocumentProcessor

openai.api_key = os.environ.get("OPENAI_API_KEY", "")

class ChatEngine:
    def __init__(self):
        self.processor = DocumentProcessor()
        self.history: dict = {}  # session_id -> list of messages

    def _get_history(self, session_id: str) -> list:
        if session_id not in self.history:
            self.history[session_id] = []
        return self.history[session_id]

    def answer(self, query: str, session_id: str = "default") -> str:
        context_chunks = self.processor.search(query, top_k=3)
        context = "\n\n".join(context_chunks) if context_chunks else ""

        system_prompt = (
            "You are VRINDA, an intelligent document assistant. "
            "Answer the user's question based only on the provided document context. "
            "If the answer is not in the context, say so politely and offer to help with something else. "
            "Be concise, accurate, and helpful.\n\n"
            f"Document Context:\n{context}"
        )

        history = self._get_history(session_id)
        messages = [{"role": "system", "content": system_prompt}]
        messages += history[-6:]  # keep last 3 turns
        messages.append({"role": "user", "content": query})

        try:
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=messages,
                max_tokens=512,
                temperature=0.3,
            )
            answer = response.choices[0].message["content"].strip()
        except openai.error.AuthenticationError:
            answer = "API key not configured. Please set OPENAI_API_KEY in your environment."
        except Exception as e:
            answer = f"Something went wrong: {str(e)}"

        history.append({"role": "user", "content": query})
        history.append({"role": "assistant", "content": answer})
        return answer

    def clear_history(self, session_id: str = None):
        if session_id:
            self.history.pop(session_id, None)
        else:
            self.history.clear()
