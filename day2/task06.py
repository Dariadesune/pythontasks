# TODO: Напишите асинхронную программу, которая отправляет HTTP-запросы к трём различным веб-сайтам:
#  "https://www.yandex.com", "https://www.google.com" и "https://www.python.org".
#  Как только от одного из сайтов будет получен ответ,
#  необходимо отменить выполнение запросов к остальным сайтам
#  и вывести время, затраченное на получение первого ответа.


import asyncio
import aiohttp
import time

async def fetch(session, url):
    async with session.get(url) as response:
        await response.read()
        return url, response.status

async def main():
    urls = [
        "http://www.yandex.com",
        "http://www.google.com",
        "http://www.python.org"
    ]

    start_time = time.perf_counter()

    async with aiohttp.ClientSession() as session:

        tasks = [
            asyncio.create_task(fetch(session, url))
            for url in urls
        ]

        done, pending = await asyncio.wait(
            tasks,
            return_when=asyncio.FIRST_COMPLETED
        )
        end_time = time.perf_counter()

        for task in done:
            try:
                url, status = task.result()
                print(f"first responce of:{url}")
                print(f"HTTP status: {status}")
                print(f"Time: {end_time - start_time:.2f}sec.")
            except Exception as e:
                print(f"Error:{e}")

        for task in pending:
            task.cancel()

        await asyncio.gather(*pending, return_exceptions=True)

if __name__ == "__main__":
    asyncio.run(main())