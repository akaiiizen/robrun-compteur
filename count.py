import os, requests

n = requests.get(
    "https://api.steampowered.com/ISteamUserStats/GetNumberOfCurrentPlayers/v1/",
    params={"appid": os.environ["STEAM_APPID"]}, timeout=15
).json()["response"]["player_count"]
print("Joueurs Steam :", n)

r = requests.patch(
    f"https://discord.com/api/v10/channels/{os.environ['CHANNEL_ID'].strip()}",
    headers={"Authorization": f"Bot {os.environ['DISCORD_TOKEN'].strip()}"},
    json={"name": f"🎮 Joueurs : {n:,}".replace(",", " ")},
    timeout=15,
)
print("Discord :", r.status_code, r.text)
r.raise_for_status()
