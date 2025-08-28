# backend.py
from flask import Flask, request, jsonify
from dotenv import load_dotenv
import os

from langgraph.graph import StateGraph
from langgraph.checkpoint.memory import MemorySaver
from langchain_google_genai import ChatGoogleGenerativeAI
from langsmith import Client

load_dotenv()

# Flask app
app = Flask(__name__)


# LLM
llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash", temperature=0)

# Define state
class State(dict):
    query: str
    draft_answer: str
    human_feedback: str
    final_answer: str

# Node functions
def generate_draft(state: State):
    query = state["query"]
    draft = llm.invoke(f"Answer this user query:\n\n{query}")
    return {"draft_answer": draft.content}

def human_review(state: State):
    return {}

def finalize_answer(state: State):
    return {"final_answer": state.get("human_feedback", state["draft_answer"])}

graph = StateGraph(State)
graph.add_node("generate", generate_draft)
graph.add_node("review", human_review)
graph.add_node("finalize", finalize_answer)

graph.add_edge("generate", "review")
graph.add_edge("review", "finalize")
graph.set_entry_point("generate")
graph.set_finish_point("finalize")

memory = MemorySaver()
app_graph = graph.compile(checkpointer=memory)


@app.route("/generate_draft", methods=["POST"])
def generate():
    data = request.json
    state = {"query": data["query"]}
    result = app_graph.invoke(state, config={"configurable": {"thread_id": "api-session"}})
    return jsonify({"draft_answer": result["draft_answer"]})

@app.route("/finalize", methods=["POST"])
def finalize():
    data = request.json
    state = {
        "query": data["query"],
        "draft_answer": data["draft_answer"],
        "human_feedback": data.get("human_feedback")
    }
    final = app_graph.invoke(state, config={"configurable": {"thread_id": "api-session"}})
    return jsonify({"final_answer": final["final_answer"]})


if __name__ == "__main__":
    app.run(port=5000, debug=True)
