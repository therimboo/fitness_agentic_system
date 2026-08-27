
from langchain_core.exceptions import OutputParserException
from langchain_core.messages import AIMessage
from pydantic_core import ValidationError

from src.fitness_agent.llm.client import get_llm
from src.fitness_agent.prompts.intake import build_intake_prompt

from .schemas import IntakeResponse, UserProfile
from .states import REQUIRED_FIELDS, AgentState


def intake_node(state: AgentState) -> AgentState:
    """
    Extract profile fields from the client's last message and ask the next
    missing question. Runs once per turn, the graph invocation ends here and
    waits for the next human reply.
    """
    last_message = state["messages"][-1].content
    missing = state["missing_fields"] or REQUIRED_FIELDS
    prompt = build_intake_prompt(state["user_profile"], missing, last_message)

    intake_llm = get_llm().with_structured_output(IntakeResponse)

    try:
        # Directly returns an IntakeResponse Pydantic instance
        response: IntakeResponse = intake_llm.invoke(prompt)
        print(f"[Intake Node] Extracted fields: {response.extracted}")
    except (OutputParserException, ValidationError) as e:
        # Catch ONLY output parsing or Pydantic validation failures
        print(f"LLM structured output validation failed: {e}")
        response = IntakeResponse(
            extracted={}, reply="I didn't quite get that. Could you clarify?"
        )
    # Access fields directly via dot-notation (response.extracted, response.reply)
    if isinstance(response.extracted, UserProfile):
        state["user_profile"].update(response.extracted.model_dump(exclude_none=True))
    elif isinstance(response.extracted, dict):
        state["user_profile"].update(
            {k: v for k, v in response.extracted.items() if v is not None}
        )
    state["messages"].append(AIMessage(content=response.reply))
    print(f"[Intake Node] Updated user profile: {state['user_profile']}")

    still_missing = [f for f in REQUIRED_FIELDS if not state["user_profile"].get(f)]
    state["missing_fields"] = still_missing
    state["intake_complete"] = len(still_missing) == 0

    return state


def check_profile_complete(state: AgentState) -> str:
    """
    Conditional edge: routes to 'complete' or 'incomplete'. Pure logic,
    no LLM call — keep routing decisions cheap and deterministic.
    """
    return "complete" if state.get("intake_complete") else "incomplete"


def profile_ready_node(state: AgentState) -> AgentState:
    """Placeholder for now — this is where the supervisor will hand off to
    the nutritionist and coach agents next."""
    print(f"[Profile Ready Node] Profile is complete: {state['user_profile']}")
    state["messages"].append(
        AIMessage(
            content=(
                "Great, I have everything I need! "
                "(nutritionist + coach agents plug in here next)"
            )
        )
    )
    return state
