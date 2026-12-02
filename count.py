import os, requests

n = requests.get(
    "https://api.steampowered.com/ISteamUserStats/GetNumberOfCurrentPlayers/v1/",
    params={"appid": os.environ["STEAM_APPID"]}, timeout=15
).json()["response"]["player_count"]

requests.patch(
    f"https://discord.com/api/v10/channels/{os.environ['CHANNEL_ID']}",
    headers={"Authorization": f"Bot {os.environ['DISCORD_TOKEN']}"},
    json={"topic": f"🎮 Joueurs connectés sur ROB RUN (Steam) : {n}"},
    timeout=15,
).raise_for_status()
