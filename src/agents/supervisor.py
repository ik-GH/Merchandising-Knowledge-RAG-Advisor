
from src.agents.state import AgentState


def supervisor_agent(state: AgentState) -> AgentState:
    question = state["question"].lower()

    # Check returns first to avoid product-related false matches
    if any(word in question for word in [
        "return", "refund", "damaged", "exchange"
    ]):
        agent_name = "returns"

    elif any(word in question for word in [
        "promotion", "discount", "offer", "coupon"
    ]):
        agent_name = "promotion"

    elif any(word in question for word in [
        "inventory", "stock", "replenishment",
        "out of stock", "availability"
    ]):
        agent_name = "inventory"

    elif any(word in question for word in [
        "product", "sku", "price", "brand", "details"
    ]):
        agent_name = "product"

    else:
        agent_name = "general"

    print(f"Supervisor selected: {agent_name}")

    return {
        **state,
        "agent_name": agent_name
    }
