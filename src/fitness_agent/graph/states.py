from typing import TypedDict

from langchain_core.messages import BaseMessage

from src.fitness_agent.graph.schemas import UserProfile

# The fields intake must collect before we can move on to the
# nutritionist / coach agents.
REQUIRED_FIELDS = [
    "name",
    "weight",
    "height",
    "age",
    "conditions",
    "training_history",
    "daily_activity",
    "goals",
]


class AgentState(TypedDict):
    messages: list[BaseMessage]
    user_profile: UserProfile
    missing_fields: list[str]
    intake_complete: bool
