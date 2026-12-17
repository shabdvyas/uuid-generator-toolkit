"""UUID generator toolkit."""
import uuid
def generate(version=4,namespace="example.com",name="shabd",count=1):
    out=[]
    for i in range(count):
        if version==1: out.append(uuid.uuid1())
        elif version==3: out.append(uuid.uuid3(uuid.NAMESPACE_DNS,name))
        elif version==5: out.append(uuid.uuid5(uuid.NAMESPACE_DNS,name))
        else: out.append(uuid.uuid4())
    return out
def inspect(u):
    return {"uuid":str(u),"version":u.version,"variant":u.variant,"hex":u.hex,"urn":u.urn,"int_digits":len(str(u.int))}
def demo():
    for v in (1,3,4,5):
        u=generate(v)[0]; info=inspect(u); print(f"v{v}: {info['uuid']} variant={info['variant']}")
    bulk=generate(4,count=1000); print("1000 v4 unique:",len(set(bulk))==1000)
    print("v5 deterministic:",generate(5)[0]==generate(5)[0])
if __name__=="__main__": demo()
