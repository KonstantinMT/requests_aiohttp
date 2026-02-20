import requests
import os
import json
import aiohttp
import asyncio


# # ----------ЗАДАНИЕ 1-Е, С requests ---------------------------------------------

r = requests.get('https://jsonplaceholder.typicode.com/users')
r.raise_for_status()
data = r.json()

os.makedirs("requests_folder", exist_ok=True)

for i in range(len(data)):
    file = os.path.join("requests_folder", f"file{i+1}.json")
    with open(file, "w", encoding="utf-8") as f:
        json.dump(data[i], f, indent=4, ensure_ascii=False)

print("Файлы созданы.")


# # ----------ЗАДАНИЕ 2-Е, С aiohttp ---------------------------------------------

async def main():
    os.makedirs("aiohttp_folder", exist_ok=True)

    async with aiohttp.ClientSession() as session:
        async with session.get('https://jsonplaceholder.typicode.com/posts') as resp:
            data_aiohttp = await resp.json()

    for i in range(len(data_aiohttp)):
        file_aiohttp = os.path.join("aiohttp_folder", f"aiohttp_file{i+1}.json")
        with open(file_aiohttp, "w", encoding="utf-8") as f:
            json.dump(data_aiohttp[i], f, indent=4, ensure_ascii=False)

    print("Файлы созданы")

asyncio.run(main())