import json,subprocess,sys
towns=sys.argv[1:]
out=subprocess.run(['python3','tools/check_town.py'],capture_output=True,text=True).stdout
ids=[l.split("'")[1] for l in out.splitlines() if '正解だけ長い' in l]
Q={q['id']:q for q in json.load(open('data/questions.json'))['questions']}
for i in ids:
    q=Q[i]
    if q['town'] in towns:
        L=[len(c) for c in q['choices']]; need=(L[q['answer']]-2)/1.3
        print(f"{i} need>={need:.0f} | {q['question'][:50]}")
        for k,c in enumerate(q['choices']): print('   ','*' if k==q['answer'] else ' ', c, '|', (q.get('choice_explanations') or ['']*9)[k])
