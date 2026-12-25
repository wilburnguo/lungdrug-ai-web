from typing import TypedDict, Any
from langgraph.graph import StateGraph, END

class DiscoveryState(TypedDict, total=False):
    project_id: int
    disease: str
    literature_status: str
    omics_status: str
    target_status: str
    review_status: str
    evidence: list[dict[str, Any]]
    limitations: list[str]
    final_status: str

def validate_input(state: DiscoveryState):
    if not state.get("project_id"):
        return {"final_status": "blocked", "limitations": ["Missing project_id"]}
    return {"limitations": ["No live biomedical data adapters configured in v0.1."]}

def literature_node(state: DiscoveryState):
    return {
        "literature_status": "pending_adapter",
        "limitations": state.get("limitations", []) + [
            "Literature evidence not queried; PubMed/Europe PMC adapter is a next implementation task."
        ],
    }

def omics_node(state: DiscoveryState):
    return {
        "omics_status": "pending_adapter",
        "limitations": state.get("limitations", []) + [
            "Omics evidence not analyzed; GDC/TCGA and DepMap adapters are not yet configured."
        ],
    }

def target_node(state: DiscoveryState):
    return {
        "target_status": "not_ranked",
        "evidence": [],
        "limitations": state.get("limitations", []) + [
            "No target ranking is produced without traceable expression, dependency, selectivity and validation evidence."
        ],
    }

def review_node(state: DiscoveryState):
    return {
        "review_status": "not_reviewable",
        "final_status": "pending_data",
        "limitations": state.get("limitations", []) + [
            "Scientific review requires actual source datasets and reproducible analysis artifacts."
        ],
    }

def build_graph():
    graph = StateGraph(DiscoveryState)
    graph.add_node("validate", validate_input)
    graph.add_node("literature", literature_node)
    graph.add_node("omics", omics_node)
    graph.add_node("targets", target_node)
    graph.add_node("review", review_node)
    graph.set_entry_point("validate")
    graph.add_edge("validate", "literature")
    graph.add_edge("literature", "omics")
    graph.add_edge("omics", "targets")
    graph.add_edge("targets", "review")
    graph.add_edge("review", END)
    return graph.compile()

target_discovery_graph = build_graph()
