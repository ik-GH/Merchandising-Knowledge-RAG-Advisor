
import re

from src.agents.state import AgentState


def contains_keyword(question, keywords):
    for keyword in keywords:
        pattern = rf"\b{re.escape(keyword)}\b"

        if re.search(pattern, question):
            return True

    return False


def supervisor_agent(state: AgentState) -> AgentState:

    question = state["question"].lower()

    # Returns routing
    if contains_keyword(question, [
        "return", "refund", "damaged",
        "exchange", "return period"
    ]):
        agent_name = "returns"

    # Promotion routing
    elif contains_keyword(question, [
        "promotion", "discount", "offer",
        "coupon", "sale", "deal"
    ]):
        agent_name = "promotion"

    # Inventory routing
    elif contains_keyword(question, [
        "inventory", "stock", "replenishment",
        "out of stock", "availability",
        "stockout", "stockouts", "restocking",
        "stock level", "inventory management",
        "inventory procedures", "stock discrepancy"
    ]):
        agent_name = "inventory"

    # Product routing
    elif (
    re.search(r"\bsku\s*\d+\b", question)
    or contains_keyword(question, [
        "product", "sku", "price",
        "brand", "details", "catalogue",
        "catalog", "item"
    ])
):
        agent_name = "product"

    else:
        agent_name = "general"

    print(f"Supervisor selected: {agent_name}")

    return {
        **state,
        "agent_name": agent_name
    }
