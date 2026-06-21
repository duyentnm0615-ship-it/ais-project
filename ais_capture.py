import asyncio
import websockets
import json
import csv

# Thay API_KEY của bạn vào đây
API_KEY = "YOUR_API_KEY_HERE"

async def capture_ais():
    # Kết nối đến server của aisstream.io
    async with websockets.connect("wss://stream.aisstream.io/v0/stream") as websocket:
        # Cấu hình lọc cho khu vực CM-TV (10.3N, 107.0E đến 10.6N, 107.1E)
        subscribe_message = {
            "APIKey": API_KEY,
            "BoundingBoxes": [[[10.3, 107.0], [10.6, 107.1]]],
            "FilterMessageTypes": ["PositionReport"]
        }
        await websocket.send(json.dumps(subscribe_message))

        print("Đang kết nối... Đang thu thập dữ liệu AIS khu vực CM-TV...")
        
        # Mở file để ghi dữ liệu
        with open('ais_data.csv', 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(["MMSI", "Latitude", "Longitude", "Speed", "Course"])

            async for message in websocket:
                packet = json.loads(message)
                if packet["MessageType"] == "PositionReport":
                    msg = packet["Message"]["PositionReport"]
                    # Ghi thông tin quan trọng vào file
                    writer.writerow([
                        msg.get("UserID"), 
                        msg.get("Latitude"), 
                        msg.get("Longitude"), 
                        msg.get("Sog"), 
                        msg.get("Cog")
                    ])
                    print(f"Đã lưu tàu: {msg.get('UserID')} tại {msg.get('Latitude')}, {msg.get('Longitude')}")

# Chạy chương trình
asyncio.run(capture_ais())
