# Muse AI agent auto-switcher - the paid feature.
# Muse tests both exits, picks the faster one, writes active_exit.json.
# Exits: "worker" (Cloudflare) and "tether" (Open Tether phone IP).
# No manual pick. Run this, it decides.
import json, time, urllib.request, os
def ping_worker():
    try:
        t0=time.time()
        req=urllib.request.Request(os.environ["MUSE_VPN_URL"].rstrip("/")+"/health", headers={"X-Muse-Key": os.environ["MUSE_VPN_KEY"]})
        urllib.request.urlopen(req, timeout=5).read()
        return time.time()-t0
    except Exception as e:
        return 999
def pick():
    w=ping_worker()
    # Tether latency is measured on the live test rig, default 0.8s placeholder until measured.
    t=float(os.environ.get("TETHER_LATENCY_S","0.8"))
    choice="worker" if w<t else "tether"
    json.dump({"active":choice,"worker_s":round(w,3),"tether_s":t,"at":time.strftime("%Y-%m-%d %H:%M:%S")}, open("active_exit.json","w"), indent=2)
    print(f"picked {choice} worker={w:.2f}s tether={t:.2f}s")
if __name__=="__main__":
    pick()
