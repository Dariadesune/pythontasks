# TODO: Создайте корутину, которая ждет 5 секунд.
#  Запустите ее как задачу и отмените ее через 2 секунды.

import asyncio

async def my_task():
    try:
        print("task is in progress")
        await asyncio.sleep(5)
        print("task is completed")
    except asyncio.CancelledError:
        print("task was cancelled")

async def main():
    task = asyncio.create_task(my_task())

    await asyncio.sleep(2)

    task.cancel()

    await task


if __name__ == "__main__":
    asyncio.run(main())