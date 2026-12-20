
from langgraph.graph import StateGraph, START, END

from src.agents.state import AgentState
from src.agents.supervisor import supervisor_agent
from src.agents.product_agent import product_agent
from src.agents.returns_agent import returns_agent
from src.agents.promotion_agent import promotion_agent
from src.agents.inventory_agent import inventory_agent


# Select the correct specialist based on supervisor output
def route_to_agent(state: AgentState):
    return state["agent_name"]


# Create the LangGraph workflow
workflow = StateGraph(AgentState)

# Register nodes
workflow.add_node("supervisor", supervisor_agent)
workflow.add_node("product", product_agent)
workflow.add_node("returns", returns_agent)
workflow.add_node("promotion", promotion_agent)
workflow.add_node("inventory", inventory_agent)


# Define workflow entry point
workflow.add_edge(START, "supervisor")

# Route supervisor output to the correct specialist
workflow.add_conditional_edges(
    "supervisor",
    route_to_agent,
    {
        "product": "product",
        "returns": "returns",
        "promotion": "promotion",
        "inventory": "inventory",
        "general": "product"
    }
)

# Finish after specialist generates answer
workflow.add_edge("product", END)
workflow.add_edge("returns", END)
workflow.add_edge("promotion", END)
workflow.add_edge("inventory", END)


# Compile graph
agent_graph = workflow.compile()


def run_agentic_workflow(question: str):

    initial_state = {
        "question": question,
        "agent_name": None,
        "context": None,
        "answer": None
    }

    result = agent_graph.invoke(initial_state)

    return result["answer"]
