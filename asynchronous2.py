import asyncio
import time

async def say_something(delay, what_to_say):
    await asyncio.sleep(delay)
    print(what_to_say)

async def concurrent_func():
    task1 = asyncio.create_task(say_something(3, "first task with 3 second delay"))
    task2 = asyncio.create_task(say_something(1, "second task with 1 second delay"))

    await task1
    await task2

if __name__ == "__main__":
    asyncio.run(concurrent_func())