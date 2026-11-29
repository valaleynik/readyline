"""Shared helper for the enrich-chapterN.py scripts. Inserts blocks into authored lessons; safe to run twice."""
import json, os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "content", "exams", "nj-life", "lessons")

def P(question, options, answer, right, wrong, facts):
    return {"question": question, "options": options, "answer": answer, "right": right, "wrong": wrong, "facts": facts}

def chat(part, client, client_line, me_line, ask, me_who="You, the producer"):
    return {"type": "chat", "part": part, "lines": [{"who": client, "text": client_line}, {"who": me_who, "me": True, "text": me_line}], "ask": ask}

def harder(*cases, part="Harder cases"):
    return {"type": "cases", "part": part, "cases": list(cases)}

def enrich(lid, before_checks=(), after_story=(), numbers=(), length=None):
    """after_story blocks go right after the opening story; before_checks blocks go before the first check.
    A traps block whose item is also a check replaces that check, so a question is never revealed then asked."""
    path = os.path.join(D, f"{lid}.json")
    L = json.load(open(path))
    blocks = L["blocks"]
    for blk in reversed(list(after_story)):
        if blk not in blocks: blocks.insert(1, blk)
    for blk in before_checks:
        if blk in blocks: continue
        i = next(k for k, b in enumerate(blocks) if b["type"] in ("check", "wrapup"))
        blocks.insert(i, blk)
    trap_items = {b["item"] for b in blocks if b["type"] == "traps"}
    L["blocks"] = [b for b in blocks if not (b["type"] == "check" and b["item"] in trap_items)]
    for n in numbers:
        if n not in L["storyNumbers"]: L["storyNumbers"].append(n)
    if length: L["length"] = length
    json.dump(L, open(path, "w"), indent=2, ensure_ascii=False)
