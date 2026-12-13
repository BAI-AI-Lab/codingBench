"""Write data/statements100.json: the statements of the 100 problems of problems100.json, from LiveCodeBench
release_v6, and check that each evaluated problem's statement is in the prompts the three models were sent.

Run on the server, where the dataset and the runs are:
  python3 fetch_statements.py /data/hx/code_bench/data/code_generation_lite /data/hx/code_bench/runs
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MODELS = ("kimi-k3.1-pro", "deepseek-flash", "deepseek-v4-pro")


def main(lcb_dir, runs_dir):
    want = {p["question_id"] for p in json.load(open(os.path.join(HERE, "problems100.json")))}
    out = {}
    for f in ("test6.jsonl", "test5.jsonl", "test4.jsonl", "test3.jsonl", "test2.jsonl", "test.jsonl"):
        if not want - set(out):
            break
        for line in open(os.path.join(lcb_dir, f), encoding="utf-8"):
            i = line.find('"question_id": "')
            if i < 0:
                continue
            q = line[i + 16:line.index('"', i + 16)]
            if q in want and q not in out:
                r = json.loads(line)
                out[q] = {"platform": r["platform"], "title": r["question_title"], "content": r["question_content"],
                          "starter_code": r.get("starter_code") or ""}
    assert set(out) == want, sorted(want - set(out))
    for m in MODELS:
        sent = []
        for line in open(os.path.join(runs_dir, m, "livecodebench-lcb_newest35-full", "usage.jsonl"), encoding="utf-8"):
            c = json.loads(line)
            sent.append("\n".join(x.get("content") or "" for x in c.get("messages", [])))
        found = sum(any(v["content"].strip() in t for t in sent) for v in out.values())
        assert found == 35, (m, found)
    os.makedirs(os.path.join(HERE, "data"), exist_ok=True)
    json.dump(out, open(os.path.join(HERE, "data", "statements100.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    print(f"{len(out)} statements; the 35 evaluated ones are in the prompts of all three models")


if __name__ == "__main__":
    main(*sys.argv[1:3])
