from langgraph.graph import StateGraph
from typing import TypedDict

from agents.retrieval_agent import RetrievalAgent
from agents.llm_agent import LLMAgent

retrieval_agent = RetrievalAgent()
llm_agent = LLMAgent()


class GraphState(TypedDict):

    query: str
    docs: list
    answer: str


def retrieve_node(state):

    query = state["query"]

    docs = retrieval_agent.run(query)

    return {"docs": docs}


def llm_node(state):

    query = state["query"]
    docs = state["docs"]

    answer = llm_agent.run(query, docs)

    return {"answer": answer}


workflow = StateGraph(GraphState)

workflow.add_node("retrieve", retrieve_node)
workflow.add_node("generate", llm_node)

workflow.set_entry_point("retrieve")
workflow.add_edge("retrieve", "generate")

workflow.set_finish_point("generate")

agent_app = workflow.compile()