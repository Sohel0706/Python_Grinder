import asyncio
import time

async def say_after(delay, what):
    await asyncio.sleep(delay) #pauses the coroutine but not the whole program
    print(what)

async def main():
    print(f"Started at {time.strftime("%X")}")
    await say_after(4, "hello")
    await say_after(1, "world")
    task1 = asyncio.create_task(say_after(5, "hello concurrent")) #creates asynchronous task
    task2 = asyncio.create_task(say_after(1, "world concurrent"))
    print(f"Ended at {time.strftime("%X")}")

    await task1 #executes the task concurrently
    await task2

if __name__ == "__main__":
    asyncio.run(main())

