<div align="center">
<img src="https://capsule-render.vercel.app/api?type=waving&color=0:7c5cfc,100:f472b6&height=180&section=header&text=MuseAi-VPN&fontSize=42&fontColor=ffffff&animation=fadeIn" alt="MuseAi-VPN banner" />
# MuseAi-VPN
> Muse VPN - different type, not traditional. Cloudflare Worker exit, paid key only, AI auto-switch between Worker and Open Tether.
![Muse AI](https://img.shields.io/badge/Muse%20AI-7c5cfc?style=for-the-badge)
![museai](https://img.shields.io/badge/museai-7c5cfc?style=flat-square)
![FedPromptly](https://img.shields.io/badge/FedPromptly-fedpromptly.com-ff7a59?style=flat-square)
</div>
---

![MuseAi](docs/header.png)

# Muse VPN

![Muse VPN hero](assets/hero.svg)

Different type, not traditional. No VPN server farm.

Cloudflare Worker is the exit. Client goes to the Worker, the Worker goes to the internet. The IP the internet sees is a Cloudflare IP.

![Muse VPN logo](assets/logo.svg)

## What it is

- A paid proxy VPN, built for Muse AI.
- 1 minute up is enough to prove it works.
- IP changing to down the street still counts. The point is the IP changes and the traffic goes through the Worker.
- AI assisted auto switching is the paid feature. Muse tests the exits and picks the faster one. No manual pick.

## What it is not

- Not a traditional VPN. No WireGuard server, no OpenVPN server, no server farm to run.
- Not free. No key, no use. Every request needs `X-Muse-Key`.

## How it works

![Muse VPN architecture](assets/architecture.svg)

```
Phone / PC -> Cloudflare Worker -> internet
Phone / PC -> Open Tether -> internet (second exit)
Muse picks the faster exit
```

Worker endpoints, all need the key:

- `GET /health` - up check. Returns ok, Cloudflare colo, and time.
- `GET /ip` - returns the egress IP through the Worker.
- `GET /proxy?url=https://example.com` - fetches that URL through the Worker and returns it.

## Files

- `worker.js` - the Cloudflare Worker. Key check, /health, /ip, /proxy.
- `wrangler.toml` - Worker name `muse-vpn`.
- `client.py` - minimal proof client. Prints your direct IP, then your IP through the Worker, and if it changed.
- `ai_switch.py` - AI auto switcher. Tests Worker vs Open Tether, picks the faster exit, writes `active_exit.json`.

## Deploy

1. `wrangler deploy`
2. `wrangler secret put MUSE_VPN_KEY`
3. Set the route in Cloudflare to the flat path on www.fedpromptly.com, no subdomain.
4. Test only URL is the workers.dev URL. Never put a workers.dev URL in a public post.

## 1 minute test

![Muse VPN 1 minute IP test](assets/ip-test.svg)

Set the key and the Worker URL, then run the client:

```
MUSE_VPN_KEY=<key> MUSE_VPN_URL=<worker url> python3 client.py
```

You should see a direct IP, then a different IP through the Worker, and `changed: True`.

Or curl it directly:

```
curl -H "X-Muse-Key: <key>" <worker url>/health
curl -H "X-Muse-Key: <key>" <worker url>/ip
```

## AI auto switch

![Muse VPN AI auto switch](assets/ai-switch.svg)

```
MUSE_VPN_URL=<worker url> MUSE_VPN_KEY=<key> python3 ai_switch.py
```

It writes `active_exit.json` with the picked exit, `worker` or `tether`, and the measured times.

## Status

Code is in this repo. Worker is not deployed yet. Deploy and key setup are the next step, then the 1 minute test.
