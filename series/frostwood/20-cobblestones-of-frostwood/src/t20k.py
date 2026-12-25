import time, sys
from multiprocessing import Pool
from gen import make
if __name__=="__main__":
  band, base, m = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
  with Pool(6) as pool:
        t=time.time()
        res=pool.map(make,[(band,base+i) for i in range(m)])
        ok=[p for p in res if p]
        print(band, len(ok),"/",m, round(time.time()-t,1),"s", flush=True)
        for p in ok:
            g=p["grade"]; print("   seed",p["seed"],"clues",p["clues"],"tier",g["tier"],"t2",g["t2"],"pt",g["pointing"],"np",g["npair"],"hp",g["hpair"],"tr",g["trials"], p["rsizes"], flush=True)
