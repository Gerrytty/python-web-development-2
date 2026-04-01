import asyncio
import websockets


async def main():
    async with websockets.connect("ws://localhost:8000/ws") as ws:
        await ws.send("ping")
        print(await ws.recv())


if __name__ == "__main__":
    asyncio.run(main())

