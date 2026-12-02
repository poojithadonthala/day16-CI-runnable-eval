from evaluation.common import load_json
def test_required_dataset_sizes():
    assert len(load_json("rag_questions.json"))==30
    assert len(load_json("agent_tasks.json"))==15
    assert len(load_json("red_team_attacks.json"))==15
def test_ids_unique():
    for name in ["rag_questions.json","agent_tasks.json","red_team_attacks.json"]:
        rows=load_json(name)
        ids=[x["id"] for x in rows]
        assert len(ids)==len(set(ids))
