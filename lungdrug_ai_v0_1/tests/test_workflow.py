from app.workflows.target_discovery import target_discovery_graph

def test_workflow_does_not_invent_targets():
    result = target_discovery_graph.invoke({
        "project_id": 1,
        "disease": "lung adenocarcinoma",
        "evidence": [],
        "limitations": [],
    })
    assert result["final_status"] == "pending_data"
    assert result["target_status"] == "not_ranked"
    assert result["evidence"] == []
