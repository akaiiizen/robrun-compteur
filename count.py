import os, requests

H = {"Authorization": f"Bot {os.environ['DISCORD_TOKEN'].strip()}"}
cid = os.environ["CHANNEL_ID"].strip()

me = requests.get("https://discord.com/api/v10/users/@me", headers=H, timeout=15)
print("Bot :", me.status_code, me.json().get("username"))

g = requests.get("https://discord.com/api/v10/users/@me/guilds", headers=H, timeout=15)
print("Serveurs :", [x["name"] for x in g.json()])

c = requests.get(f"https://discord.com/api/v10/channels/{cid}", headers=H, timeout=15)
print("Salon :", c.status_code, c.text[:200])
