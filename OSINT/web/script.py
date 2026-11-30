import requests
import time

URL = "http://10.83.5.70/api/state"

last_race = None

while True:
    try:
        s = requests.get(URL, timeout=3).json()

        if s["race_number"] != last_race:
            print("\nNEW RACE:", s["race_number"])
            last_race = s["race_number"]

        print(
            f'Timer={s["timer"]:5.1f} | '
            f'Points={s["user_points"]} | '
            f'Bet={s["user_bet"]}'
        )

    except Exception as e:
        print("Error:", e)

    time.sleep(0.5)
