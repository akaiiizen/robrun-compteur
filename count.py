import os, requests

H = {"Authorization": f"Bot {os.environ['DISCORD_TOKEN'].strip()}"}

guilds = requests.get("https://discord.com/api/v10/users/@me/guilds", headers=H, timeout=15).json()
gid = guilds[0]["id"]

chans = requests.get(f"https://discord.com/api/v10/guilds/{gid}/channels", headers=H, timeout=15).json()
for c in chans:
    if c["type"] == 2:  # salons vocaux
        print("VOCAL :", c["name"], "->", c["id"])
