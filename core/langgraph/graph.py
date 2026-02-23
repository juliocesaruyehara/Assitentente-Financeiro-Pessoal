from typing import TypedDict, Annotated
from pydantic import BaseModel
from langgraph.graph.message import add_messages
from langgraph.graph import StateGraph, END

class AgentState(BaseModel):
    messages: Annotated[list, add_messages] 
    user_id: str 
    intent: str 
    pending_transaction: dict
    
workflow = StateGraph(AgentState)
workflow.add_conditional_edges(
    r
)