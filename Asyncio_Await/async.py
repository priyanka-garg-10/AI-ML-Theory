## async def - declare a coroutine (special function that can be paused 
## await - pauses execution untill result is ready
# event loop = the engine that runs and schdule coroutine in pyhton

import asyncio
import time

async def brew_chai():
    print("Brwing chai...")
    await asyncio.sleep(2)
    print("Chai is ready")

asyncio.run(brew_chai())

# ---------------------- #
async def brew(name):
    print(f"Brewing {name}...")
    await asyncio.sleep(3)
    # time.sleep(3)
    print(f" {name} is ready...")


async def main():
    await asyncio.gather(
        brew("Masala chai"),
        brew("Green chai"),
        brew("Ginger chai"),
    )

asyncio.run(main())