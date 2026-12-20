
from src.agents.state import AgentState
from src.generation.rag_chain import generate_answer


def inventory_agent(state: AgentState) -> AgentState:

    question = state["question"]

    print("Inventory Agent is processing the question...")

    answer = generate_answer(question)

    return {
        **state,
        "agent_name": "inventory",
        "answer": answer
    }
