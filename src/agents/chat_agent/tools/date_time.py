import time
from langchain.tools import tool

@tool
def get_current_date_and_time() -> str:
    """
    Get the current date and time as a string.
    """
    return time.ctime()
