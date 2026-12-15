# TODO: Напишите асинхронную программу, которая запускает n асинхронных функции. 
#  n - задайте самостоятельно.
#  Каждая функция должна возвращать случайное целое число в диапазоне от 0 до 10
#  и выполняться за случайное время от 1 до 5 секунд
#  После завершения всех функций найдите сумму всех полученных результатов и выведите её на экран.

import asyncio
import random

async def task(number):
    delay = random.randint(1, 5)
    result = random.randint(0, 10)

    await asyncio.sleep(delay)

    print(f"task {number}: result = {result}, time = {delay} sec.")

    return result


async def main():
    results = await asyncio.gather(
        task(1),
        task(2),
        task(3),
        task(4),
        task(5)
    )

    total = sum(results)

    print(f"the sum of the results: {results}")
    print(f"the sum of all results: {total}")

if __name__ == "__main__":
    asyncio.run(main())
    