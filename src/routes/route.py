from fastapi import APIRouter
from src.handlers.handler import chat_agent_handler,get_all_threads_handler, chat_history_handler
from src.agents.chat_agent.states.chat_agent_state import ChatAgentState

router = APIRouter()  # MUST be before decorators


@router.post("/chat/{thread_id}")
def chat_agent_route(thread_id: str, message: str) -> ChatAgentState:
    """
    API route to handle chat agent messages.
    """
    return chat_agent_handler(thread_id=thread_id, message=message)
   

@router.get("/chat/threads")
def get_all_threads() -> list[str | None]:
    """
    API route to get all chat threads.
    """
    return get_all_threads_handler()



@router.get("/chat/history/{thread_id}")
def get_chat_history(thread_id: str) -> ChatAgentState | dict[None, None]:
    """
    API route to get chat history for a specific thread.
    """
    return chat_history_handler(thread_id=thread_id)