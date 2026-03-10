import numpy as np

def normalize(v):

    arr=np.array(v)

    if arr.max()==arr.min():
        return np.zeros_like(arr)

    return (arr-arr.min())/(arr.max()-arr.min())


def carbon_first(metrics):
    return min(metrics,key=lambda x:x["carbon"])


def cost_first(metrics):
    return min(metrics,key=lambda x:x["cost"])


def latency_first(metrics):
    return min(metrics,key=lambda x:x["latency"])


def hybrid_policy(metrics,wc=0.6,wo=0.25,wl=0.15):

    carbons=normalize([m["carbon"] for m in metrics])
    costs=normalize([m["cost"] for m in metrics])
    lats=normalize([m["latency"] for m in metrics])

    scores=[]

    for i,m in enumerate(metrics):

        score=wc*carbons[i]+wo*costs[i]+wl*lats[i]

        scores.append((score,m))

    return min(scores,key=lambda x:x[0])[1]