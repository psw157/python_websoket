import asyncio
import os
from http import HTTPStatus
import websockets


async def get_message(websocket):
    async for message in websocket:
        # 모든 클라이언트에게 메시지 브로드캐스트
        for client in websocket.server.websockets:
            if client != websocket:
                await client.send(message)

async def main():
    async with websockets.serve(get_message, "localhost", 8080):
        print(f"WebSocket 서버 시작됨 (port=8080)")
        await asyncio.Future()


if __name__ == "__main__":
    asyncio.run(main())