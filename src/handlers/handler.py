from src.agents.chat_agent.graph import create_chat_agent_graph
from langchain.messages import HumanMessage
from src.agents.chat_agent.graph import checkpointer
from src.agents.chat_agent.states.chat_agent_state import ChatAgentState


graph = create_chat_agent_graph()

def chat_agent_handler(thread_id: str, message: str) -> ChatAgentState:
    """
    Handles chat agent requests by invoking the chat agent graph with the provided message.
    """
    return graph.invoke(
        input={
            "messages": [HumanMessage(content=message)]
        },
        config = {
            "configurable": {
                "thread_id": thread_id
            }
        }
        )
def get_all_threads_handler() -> list[str | None]:
    """
    Retrieves all chat threads from the checkpointer.
    """
    all_checkpoints = graph.checkpointer.list(config={})

    threads = set()
    
    for checkpointer in all_checkpoints:
        threads.add(checkpointer.config["configurable"]["thread_id"])

    return list(threads)    

def chat_history_handler(thread_id: str) -> ChatAgentState | dict[None, None]:
    """
    Retrieves chat history for a specific thread from the checkpointer.
    """
    return graph.get_state(config={
        "configurable": {
            "thread_id": thread_id
        }
    })[0]
