import asyncio
import websockets

async def hello():
    uri = "wss://python-websoket.onrender.com"
    # 서버에 비동기 접속
    async with websockets.connect(uri) as websocket:
        msg = "안녕하세요, 웹소켓 세계!"
        print(f"송신: {msg}")
        await websocket.send(msg)

        # 서버의 실시간 응답 대기
        response = await websocket.recv()
        print(f"수신: {response}")

if __name__ == "__main__":
    asyncio.run(hello())