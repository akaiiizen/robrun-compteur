import os, requests

n = requests.get(
    "https://api.steampowered.com/ISteamUserStats/GetNumberOfCurrentPlayers/v1/",
    params={"appid": os.environ["STEAM_APPID"]}, timeout=15
).json()["response"]["player_count"]

requests.patch(
    f"https://discord.com/api/v10/channels/{os.environ['CHANNEL_ID']}",
    headers={"Authorization": f"Bot {os.environ['DISCORD_TOKEN']}"},
    json={"name": f"🎮 Joueurs : {n:,}".replace(",", " ")},
    timeout=15,
).raise_for_status()
