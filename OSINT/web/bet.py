import asyncio, aiohttp

async def bet(session, horse, amount):
    async with session.post("http://10.83.5.70/api/bet",
                            json={"horse": horse, "amount": amount}) as r:
        return r.status, await r.text()

async def main():
    # Tire sur TOUS les chevaux avec TOUS tes points, en parallèle
    async with aiohttp.ClientSession() as s:
        tasks = [bet(s, h, 9) for h in range(16)]
        for r in await asyncio.gather(*tasks):
            print(r)

asyncio.run(main())
