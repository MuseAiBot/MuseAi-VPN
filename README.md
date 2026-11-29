# Muse VPN
Different type, not traditional. No VPN server farm.
Cloudflare Worker is the exit. Client -> Worker -> internet. Egress IP is a Cloudflare IP.
Paid only: X-Muse-Key header must match MUSE_VPN_KEY secret. No key, no use.
1 minute up is enough to prove it: GET /health, GET /ip shows the IP change.
Domain: flat path on www.fedpromptly.com, no subdomain, no workers.dev in public posts.
GitHub holds this code. Cloudflare holds the Worker and the secret.
AI auto-switch: ai_switch.py tests Worker vs Open Tether, picks the faster exit, writes active_exit.json. That switching is the paid feature.
Deploy: wrangler deploy, then `wrangler secret put MUSE_VPN_KEY`, then set the route in Cloudflare.
