from src.agents.state import AgentState
from src.generation.rag_chain import generate_answer

def promotion_agent(state: AgentState) -> AgentState:

    question = state["question"]

    print("Promotion Agent is processing the question...")

    answer = generate_answer(question)

    return{
        **state,
        "agent_name": "promotion",
        "answer": answer
    }