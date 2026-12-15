# TODO: Создайте несколько асинхронных задач с разными задержками.
#  Используйте asyncio.as_completed() для обработки результатов задач по мере их завершения.
#  Выведите результаты каждой задачи сразу после ее завершения.

import asyncio
import random

async def task(number):
    delay = random.randint(1, 5)
    await asyncio.sleep(delay)
    return f"task {number} was completed in {delay} second"

async def main():
    tasks = [
        asyncio.create_task(task(1)),
        asyncio.create_task(task(2)),
        asyncio.create_task(task(3)),
        asyncio.create_task(task(4))
    ]
    for completed_task in asyncio.as_completed(tasks):
        result = await completed_task
        print(result)

if __name__ == "__main__":
    asyncio.run(main())

