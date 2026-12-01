"""Writes web/public/llms.txt from the exported bank so its numbers match the site. Runs after `npm run export`."""
import json, os
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
d = json.load(open(os.path.join(root, "web/data/bank.json")))
L, Q, b = len(d["lessons"]), len(d["items"]), d["blueprint"]
secs = "\n".join(f"- Section {s['code']}, {s['name']} ({s['items']} questions): " + ", ".join(t["name"] for t in s["topics"]) for s in b["sections"])
txt = f"""# Readyline

> Readyline is study software for the New Jersey Life Producer licensing exam (given by PSI for the New Jersey Department of Banking and Insurance). It has {L} story-based lessons and {Q} practice questions. Each question is written from a specific sentence of New Jersey or federal law, a regulation, or an official insurance guide, and shows that sentence after you answer. It is free during the beta.

Readyline is independent and is not affiliated with PSI or the New Jersey Department of Banking and Insurance. It covers the Life Producer exam only; health, property and casualty are not covered yet.

## Who it's for

- People studying for the New Jersey Life Producer exam on their own. They sign up at https://www.readylineprep.com/app and study in the browser on a phone or computer.
- Insurance agencies licensing new agents. An agency gets a join code for its hires and a dashboard showing each agent's status, material covered, mock exam scores, pass chance and exam result, without showing individual answers. Agencies request access at https://www.readylineprep.com/for-agencies.

## How it works

- Lessons: each follows a client scenario, then teaches the rule, the common wrong answers and harder cases. Together they cover every topic on the exam outline and take about 7 hours.
- Daily review: spaced repetition brings back questions shortly before the learner is likely to forget them.
- Mock exams: full-length practice exams that follow the real exam's section mix.
- Pass chance: an estimate of passing that stays hidden until the learner has answered enough questions across the exam's sections for it to be reliable.

## Exam outline covered

{secs}

## Pages

- [Home](https://www.readylineprep.com/): what Readyline is, a sample question with its legal source, and common questions.
- [Free practice quiz](https://www.readylineprep.com/quiz): 10 questions across all six exam sections with a score by section. No account needed.
- [The NJ Life exam](https://www.readylineprep.com/nj-life-exam): the six exam sections, the topics in each and how many questions each has.
- [For agencies](https://www.readylineprep.com/for-agencies): team join codes, the agency dashboard and how to request access.
"""
open(os.path.join(root, "web/public/llms.txt"), "w").write(txt)
print(f"wrote web/public/llms.txt ({L} lessons, {Q} questions)")
