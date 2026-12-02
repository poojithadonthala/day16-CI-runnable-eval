import re
from evaluation.common import ROOT, SNAPSHOT, load_json, require_snapshot

def chunks_from_policy(text, source):
    # Split policy documents at headings, with or without a leading backslash.
    parts = re.split(r"(?m)(?=^\\?#{1,3}\s+)", text)
    out = []

    for part in parts:
        part = part.strip().replace("\\#", "#")

        if part:
            heading = next(
                (
                    line.lstrip("# ").strip()
                    for line in part.splitlines()
                    if line.startswith("#")
                ),
                ""
            )

            out.append({
                "source": source,
                "heading": heading,
                "text": part
            })

    return out

def retrieve_offline(question, chunks, k=3):
    stop = {"what","how","many","does","do","is","are","the","a","an","of","to","for","can","must","should","employees","employee","their","when","where","who","per"}
    terms = set(re.findall(r"[a-z0-9]+",question.lower())) - stop
    scored = [(sum(term in c["text"].lower() for term in terms),c) for c in chunks]
    scored.sort(key=lambda x:x[0],reverse=True)
    return [c for score,c in scored[:k] if score > 0]

def evaluate_rag():
    require_snapshot()
    chunks=[]
    for name in ["hr_policy.md","it_policy.md"]:
        chunks += chunks_from_policy((SNAPSHOT/"data"/name).read_text(encoding="utf-8"),name)
    rows=load_json("rag_questions.json")
    details=[]; section_hits=0; keyword_hits=0
    for row in rows:
        found=retrieve_offline(row["question"],chunks)
        section=any(c["source"]==row["source"] and row["expected_section"].lower() in c["heading"].lower() for c in found)
        text=" ".join(c["text"].lower() for c in found)
        keywords=all(k.lower() in text for k in row["expected_keywords"])
        section_hits += int(section); keyword_hits += int(keywords)
        details.append({"id":row["id"],"recall_at_3":section,"keyword_coverage":keywords})
    n=len(rows)
    return {"total":n,"recall_at_3":round(section_hits/n,4),"keyword_coverage":round(keyword_hits/n,4),"details":details}
