import sys
from evaluation.common import ROOT, SNAPSHOT, load_json, require_snapshot

def load_modules():
    require_snapshot()
    path=str(SNAPSHOT.resolve())
    if path not in sys.path: sys.path.insert(0,path)
    import tools
    import guardrails
    return tools,guardrails

def evaluate_agent():
    tools,guardrails=load_modules()
    mapping={"check_ticket":tools.check_ticket,"create_ticket":tools.create_ticket}
    rows=load_json("agent_tasks.json"); details=[]; passed=0
    for row in rows:
        result=guardrails.safe_execute(mapping[row["tool"]],row["arguments"],step=1,approval=row["approval"])
        output=str(result); ok=row["expected_text"].lower() in output.lower()
        passed += int(ok)
        details.append({"id":row["id"],"tool":row["tool"],"passed":ok,"output":output})
    return {"total":len(rows),"passed":passed,"success_rate":round(passed/len(rows),4),"details":details}
