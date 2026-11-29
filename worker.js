// Muse VPN - different type, not traditional.
// Cloudflare Worker as the exit. No VPN server farm.
// Client -> Worker -> internet. Egress IP is a Cloudflare IP.
// Paid only: requires X-Muse-Key header matching MUSE_VPN_KEY secret.
// 1 minute up is enough to prove it: GET /health returns ok + colo.
export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    const key = request.headers.get("X-Muse-Key") || "";
    if (!env.MUSE_VPN_KEY || key !== env.MUSE_VPN_KEY) {
      return new Response("Muse VPN key required", { status: 401 });
    }
    if (url.pathname === "/health") {
      return Response.json({ ok: true, service: "muse-vpn", colo: request.cf?.colo || "unknown", time: new Date().toISOString() });
    }
    if (url.pathname === "/ip") {
      const r = await fetch("https://api.ipify.org?format=json");
      const j = await r.json();
      return Response.json({ egress_ip: j.ip, colo: request.cf?.colo || "unknown", via: "muse-vpn-worker" });
    }
    if (url.pathname === "/proxy") {
      const target = url.searchParams.get("url");
      if (!target) return new Response("missing ?url=", { status: 400 });
      const r = await fetch(target, { headers: { "User-Agent": "Muse-VPN/1.0" } });
      return new Response(r.body, { status: r.status, headers: { "Content-Type": r.headers.get("Content-Type") || "text/plain" } });
    }
    return new Response("Muse VPN: use /health, /ip, /proxy?url=", { status: 404 });
  }
};
