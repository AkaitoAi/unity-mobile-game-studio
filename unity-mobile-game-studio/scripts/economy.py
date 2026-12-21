import argparse,json,math,random,statistics
from pathlib import Path

def simulate(data):
    for key in ["runs","attemptLimit","price","start","successCoins","failureCoins","seed"]:
        if type(data[key]) is not int or data[key]<0:
            raise ValueError(key)
    n=data["runs"]
    cap=data["attemptLimit"]
    profiles=data["profiles"]
    if not n or not cap or not isinstance(profiles,list) or not profiles or n*cap*len(profiles)>10000000:
        raise ValueError("Use nonempty profiles and 1 to 10000000 simulated steps")
    rows={}
    for profile in profiles:
        p=profile["success"]
        sec=profile["seconds"]
        name=profile["name"]
        if not isinstance(name,str) or not name.strip() or name in rows or type(p) not in (float,int) or not 0<=p<=1 or type(sec) not in (float,int) or not 0<sec<=86400:
            raise ValueError("Invalid profile")
        rng=random.Random(str(data["seed"])+"/"+name)
        times=[]
        for i in range(n):
            money=data["start"]
            count=0
            while money<data["price"] and count<cap:
                money+=data["successCoins"] if rng.random()<p else data["failureCoins"]
                count+=1
            if money>=data["price"]:
                times.append(count*sec)
        times.sort()
        rows[name]=dict(affordable=len(times),censored=n-len(times),medianReachedSeconds=statistics.median(times) if times else None,p90ReachedSeconds=times[math.ceil(len(times)*.9)-1] if times else None,expectedCoinsPerMinute=(p*data["successCoins"]+(1-p)*data["failureCoins"])*60/sec)
    return dict(seed=data["seed"],runs=n,attemptLimit=cap,profiles=rows,limit="Conditional times exclude attempts that never reached the price. Model only. Validate by playtesting.")
if __name__=="__main__":
    p=argparse.ArgumentParser(description="Simulate a single soft-currency unlock for named gameplay profiles")
    p.add_argument("settings",type=Path)
    try:
        print(json.dumps(simulate(json.loads(p.parse_args().settings.read_text(encoding="utf-8-sig"))),indent=2,allow_nan=False))
    except (OSError,TypeError,KeyError,ValueError,OverflowError) as e:
        p.error(str(e))
