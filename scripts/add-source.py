"""Register a source text in content/sources/manifest.json (hash computed from the saved .txt).
Usage: python3 scripts/add-source.py <id> <kind> <citation> <title> <act> <url> [note]
The text must already be saved, verbatim, at content/sources/<id>.txt."""
import hashlib, json, os, sys, datetime
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "content", "sources")
sid, kind, citation, title, act, url = sys.argv[1:7]
note = sys.argv[7] if len(sys.argv) > 7 else "Copied verbatim from the page via the browser."
text = open(os.path.join(ROOT, f"{sid}.txt"), encoding="utf8").read()
rec = {"id": sid, "kind": kind, "citation": citation, "title": title, "act": act, "url": url,
       "retrievedAt": datetime.date.today().isoformat(), "sha256": hashlib.sha256(text.encode("utf8")).hexdigest(),
       "verifiedAgainstOfficial": False, "note": note}
p = os.path.join(ROOT, "manifest.json")
m = json.load(open(p))
m["sources"] = [s for s in m["sources"] if s["id"] != sid] + [rec]
json.dump(m, open(p, "w"), indent=2, ensure_ascii=False)
print("registered", sid, rec["sha256"][:12], len(text), "chars")
