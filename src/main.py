from langchain_core.messages import HumanMessage

from .fitness_agent.graph.build import build_graph
from .fitness_agent.graph.states import AgentState


def run():
    app = build_graph()

    state: AgentState = {
        "messages": [],
        "user_profile": {},
        "missing_fields": [],
        "intake_complete": False,
    }

    print("Fitness Agent: Hi! What's your name, and what brings you here today?")

    while True:
        user_input = input("You: ")
        state["messages"].append(HumanMessage(content=user_input))

        state = app.invoke(state)

        last_reply = state["messages"][-1]
        print(f"Fitness Agent: {last_reply.content}")

        if state.get("intake_complete"):
            print("\n--- Collected profile ---")
            print(state["user_profile"])
            break


if __name__ == "__main__":
    run()
