import asyncio
import os
from http import HTTPStatus
import websockets


async def echo(websocket):
    async for message in websocket:
        await websocket.send(f"서버 에코: {message}")


def health_check(connection, request):
    if request.path == "/healthz":
        return connection.respond(HTTPStatus.OK, "OK\n")
    return None


async def main():
    port = int(os.environ.get("PORT", 10000))
    async with websockets.serve(
        echo,
        "0.0.0.0",
        port,
        process_request=health_check,
    ):
        print(f"WebSocket 서버 시작됨 (port={port})")
        await asyncio.Future()


if __name__ == "__main__":
    asyncio.run(main())