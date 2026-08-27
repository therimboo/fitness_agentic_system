from langgraph.graph import END, StateGraph

from src.fitness_agent.graph.nodes import (
    check_profile_complete,
    intake_node,
    profile_ready_node,
)
from src.fitness_agent.graph.states import AgentState


def build_graph():
    graph = StateGraph(AgentState)

    graph.add_node("intake", intake_node)
    graph.add_node("profile_ready", profile_ready_node)

    graph.set_entry_point("intake")

    graph.add_conditional_edges(
        "intake",
        check_profile_complete,
        {
            "complete": "profile_ready",
            "incomplete": END,  # pause here — wait for the next human message
        },
    )
    graph.add_edge("profile_ready", END)

    return graph.compile()
