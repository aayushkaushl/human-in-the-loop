# Human-in-the-Loop (HITL) AI Workflow  

This project demonstrates a **Human-in-the-Loop (HITL) AI workflow** using:  
- **Backend** → Flask (LangGraph + Google Gemini 1.5 Flash)  
- **Frontend** → Streamlit (User interface)  
- **Observability** → LangSmith (automatic tracing & run visualization)  

It allows users to ask questions, get an AI-generated draft answer, edit/approve it, and finalize the response.  

---

## 🚀 Features
- **LangGraph Workflow** with human approval step  
- **Google Gemini LLM** for draft answer generation  
- **Streamlit Frontend** for interactive HITL interface  
- **Flask Backend** exposing REST APIs  
- **LangSmith Tracing** (all queries + responses automatically logged)  
- **Reset functionality** → clean slate after each session  

---

## 🛠️ Setup Instructions

### 1. Clone the Repository
```bash
git clone https://github.com/your-username/hitl-project.git
cd hitl-project
2. Create Virtual Environment
bash
Copy code
python -m venv .venv
source .venv/bin/activate    # Mac/Linux
.venv\Scripts\activate       # Windows
3. Install Dependencies
bash
Copy code
pip install -r requirements.txt
4. Setup Environment Variables
Create a .env file in the project root:

env
Copy code
GOOGLE_API_KEY=your_gemini_api_key
LANGCHAIN_API_KEY=your_langsmith_api_key
LANGCHAIN_PROJECT=HITL-Project
LANGCHAIN_TRACING_V2=true
▶️ Run the Project
Start Backend (Flask)
bash
Copy code
cd backend
python app.py
👉 Runs at: http://127.0.0.1:5000

Start Frontend (Streamlit)
Open a new terminal:

bash
Copy code
cd frontend
streamlit run ui.py
👉 Opens at: http://localhost:8501

📡 API Endpoints (Backend)
1. Generate Draft
POST /generate_draft

json
Copy code
{
  "query": "Who is the Prime Minister of India?"
}
Response:

json
Copy code
{
  "draft_answer": "The current Prime Minister of India is Narendra Modi."
}
2. Finalize Answer
POST /finalize

json
Copy code
{
  "query": "Who is the Prime Minister of India?",
  "draft_answer": "The current Prime Minister of India is Narendra Modi.",
  "human_feedback": "The current Prime Minister of India is Aayush Kaushal"
}
Response:

json
Copy code
{
  "final_answer": "The current Prime Minister of India is Aayush Kaushal"
}
🎨 Frontend Workflow (Streamlit)
User enters a query

Backend generates a draft answer

User can edit/approve draft

Finalized answer is displayed

Reset button clears everything

🔄 HITL Workflow (LangGraph)
mermaid
Copy code
flowchart LR
    A[User Query] --> B[Generate Draft (Gemini)]
    B --> C[Human Review in Streamlit]
    C --> D[Finalize Answer via Backend]
📊 Observability with LangSmith
All interactions are logged in LangSmith.

Project name = LANGCHAIN_PROJECT from .env.

You can see:

LLM calls

Intermediate workflow states

Final answers

📂 Project Structure
bash
Copy code
.
├── backend
│   └── app.py              # Flask backend with LangGraph workflow
├── frontend
│   └── ui.py               # Streamlit frontend
├── requirements.txt
├── .env.example
└── README.md
🧩 Next Steps
🔒 Secure backend APIs with authentication

⚡ Use async workers for LLM calls (Celery/RQ)

☁️ Deploy backend on AWS/GCP/Azure and frontend on Streamlit Cloud

📈 Add monitoring dashboards (Prometheus/Grafana)

👨‍💻 Author
Built with ❤️ by Aayush Kaushal
