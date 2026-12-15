# TODO: Создайте 4 корутины, каждая из которых возвращает строку.
#  Запустите их параллельно и соберите результаты в список.
import asyncio

async def task1():
    return "task 1"

async def task2():
    return "task 2"

async def task3():
    return "task 3"

async def task4():
    return "task 4"

async def main():
    results = await asyncio.gather(
        task1(),
        task2(),
        task3(),
        task4()
    )

    print(results)


if __name__ == "__main__":
    asyncio.run(main())
