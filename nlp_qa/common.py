import json, re, string, random
from pathlib import Path
from datasets import load_dataset
OUT=Path('results'); OUT.mkdir(exist_ok=True)
def norm(s):
    if s.strip().lower() in ('cannotanswer','unanswerable','no answer'): return 'unanswerable'
    return ' '.join(re.sub(r'\b(a|an|the)\b',' ',s.lower().translate(str.maketrans('','',string.punctuation))).split())
def samples(n=10):
    # ds=load_dataset('allenai/quac',split='validation')
    ds = load_dataset(
    "allenai/quac",
    split="validation",
    trust_remote_code=True,
    streaming=True
)
    ids=list(range(len(ds))); random.Random(42).shuffle(ids)
    rows=[]
    for i in ids:
        d=ds[i]; history=[]
        context=d['context'].replace('CANNOTANSWER','').strip()
        for j,q in enumerate(d['questions']):
            a=d['answers'][j] if isinstance(d['answers'],list) else {k:v[j] for k,v in d['answers'].items()}
            refs=a['texts'] if 'texts' in a else a['text']; refs=[refs] if isinstance(refs,str) else refs
            rows.append(dict(id=f'{i}:{j}',context=context,question=q,history=' '.join(history[-3:]),refs=refs))
            history.append(q)
            if len(rows)>=n:return rows
    return rows

def save(name,obj):
    (OUT/name).write_text(json.dumps(obj,indent=2,ensure_ascii=False))
