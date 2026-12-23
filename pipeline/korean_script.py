"""Write KOREAN.md next to a story: every line with its time, who says it, the English words and the Korean meaning, for the owner to read before approving.
korean_script.py <story> <title in Korean> <who=name,...>  < lines.txt   (one Korean line per script line)"""
import sys, json
S, title, who = sys.argv[1], sys.argv[2], dict(q.split("=") for q in sys.argv[3].split(","))
J, P, K = json.load(open(S + "/script.json"))["lines"], json.load(open(S + "/plan.json")), [q for q in sys.stdin.read().split("\n") if q.strip()]
assert len(J) == len(K), (len(J), len(K))
o = [f"# {title}", "", f"길이 {sum(P['dur']):.0f}초, 장면 {len(P['dur'])}개", "", "| 시간 | 말하는 사람 | 영어 | 한국어 뜻 |", "|---|---|---|---|"]
for i, (l, k) in enumerate(zip(J, K)): t = P["line"][i]; o.append(f"| {int(t // 60)}:{int(t % 60):02d} | {who[l[0]]} | {(l[2] if len(l) > 2 else None) or l[1]} | {k} |")
open(S + "/KOREAN.md", "w").write("\n".join(o) + "\n"); print("written", S + "/KOREAN.md", len(K), "lines")
