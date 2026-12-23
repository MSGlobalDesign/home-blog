"""Write pins/queue.csv (title/description/board/link/planned time per finished pin) and add facts to data/products.yml."""
import sys, os, csv, json
sys.path.insert(0, os.path.dirname(__file__))
from collections import defaultdict
from plan_20261223 import P, B, DAYS, TIMES, ORDER
END = "#ad As an Amazon Associate I earn from qualifying purchases. The guide contains affiliate links. AI-generated illustration."
pool = defaultdict(list)
for p in P: pool[p[0]].append(p)
slots = []
for d, row in zip(DAYS, ORDER):
    for t, b in zip(TIMES, row.split()):
        slots.append((d, t, pool[b].pop(0)))
rows = []
for d, t, p in slots:
    b, asin, name, head, sub, title, facts, scene, alt = p
    desc = " ".join(facts) + " " + END
    assert len(title) <= 100 and len(desc) < 800
    rows.append(dict(date=d, time_ist=t, asin=asin, product=name, board=B[b], title=title, description=desc,
                     link=f"https://www.amazon.com/dp/{asin}?tag=msglobal07-20", image=f"pins/queue/pin_{asin}.jpg", alt_text=alt, status="queued"))
here = os.path.dirname(__file__)
if __name__ == "__main__":
    with open(os.path.join(here, "queue.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
    yml = os.path.join(here, "..", "data", "products.yml")
    have = open(yml).read()
    add = ""
    for d, t, p in slots:
        if f"\n{p[1]}:" in have or have.startswith(p[1] + ":"): continue
        add += f'{p[1]}:\n  name: {json.dumps(p[2])}\n  retailer: amazon\n  facts: {json.dumps(p[6])}\n  source: "Amazon listing title via search"\n  checked: "2026-12-23"\n  used_in: ["pinterest pin"]\n'
    open(yml, "a").write(add)
    print(len(rows), "rows;", add.count("checked"), "products added")
