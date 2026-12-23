import math,re
STOP={"the","a","and","to","of","for","in","is"}
def embed(text):
    words=[w for w in re.findall(r"[a-z]+",text.lower()) if w not in STOP]
    vocab=sorted(set(words)); return {w:words.count(w)/max(len(words),1) for w in vocab}
def cosine(a,b):
    keys=set(a)|set(b); dot=sum(a.get(k,0)*b.get(k,0) for k in keys)
    na=math.sqrt(sum(v*v for v in a.values())); nb=math.sqrt(sum(v*v for v in b.values()))
    return dot/(na*nb) if na and nb else 0
def search(query,docs,top_k=2):
    q=embed(query); ranked=sorted(((cosine(q,embed(d["text"])),d) for d in docs),key=lambda x:-x[0])
    return [{"id":d["id"],"score":round(s,3),"title":d["title"]} for s,d in ranked[:top_k]]
def summarise(text,max_sentences=2):
    sents=[s.strip() for s in text.split(".") if s.strip()]
    return ". ".join(sents[:max_sentences])+"."
def evaluate(results,relevant):
    hits=sum(r["id"] in relevant for r in results); return {"precision_at_k":round(hits/max(len(results),1),3)}
def demo():
    docs=[{"id":"d1","title":"Bluetooth pairing","text":"Pair headphones with Bluetooth and reset connection issues."},{"id":"d2","title":"Battery care","text":"Charge battery safely and check charging cable."},{"id":"d3","title":"Noise cancelling","text":"Adjust noise cancelling levels in the app."}]
    r=search("bluetooth connection pairing",docs); print(r); print(evaluate(r,{"d1"})); print(summarise(docs[0]["text"]+" Extra detail here. Third sentence."))
if __name__=="__main__": demo()
