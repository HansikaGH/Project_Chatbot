from typing import Literal
from langgraph.graph import END
from src.agents.chat_agent.states.chat_agent_state import ChatAgentState

def should_continue(state: ChatAgentState) -> Literal["tool_executor_node", END]:
    """
    Determines whether the chat agent should continue processing or end the conversation.
    """

    messages = state['messages']
    last_message = messages[-1]

# If the last message contains tool calls, continue to the tool executor node
    if last_message.tool_calls:
        return "tool_executor_node"
#otherwise, we stop(reply to user)
    return END