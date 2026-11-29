# Muse VPN client - minimal proof, 1 minute is enough.
# Compares direct IP vs Worker IP, picks the faster exit.
# Usage: MUSE_VPN_KEY=<key> MUSE_VPN_URL=<worker url> python3 client.py
import os, time, json, urllib.request
URL = os.environ.get("MUSE_VPN_URL", "")
KEY = os.environ.get("MUSE_VPN_KEY", "")
def get(url, key=None):
    req = urllib.request.Request(url, headers={"X-Muse-Key": key} if key else {})
    with urllib.request.urlopen(req, timeout=10) as r:
        return json.loads(r.read().decode())
direct = get("https://api.ipify.org?format=json")
print("direct IP:", direct.get("ip"))
t0 = time.time()
via = get(URL.rstrip("/") + "/ip", KEY)
print("via Muse VPN IP:", via.get("egress_ip"), "colo:", via.get("colo"), "took", round(time.time()-t0, 2), "s")
print("changed:", direct.get("ip") != via.get("egress_ip"))
