"""
旅游AI助手（A2A客户端）
"""
import asyncio

class TravelAgent:

    async def execute(self, query):
        """处理用户的问题"""
        book_flight_res = "北京到巴黎，上午10:00出发，机票价格是：3000元，座位类别是：商务座"
        book_hotel_res = "北京到巴黎，入住时间是：2021-01-01，退房时间是：2021-01-05，酒店价格是：5000元"
        return f"好的，机票已预定成功: {book_flight_res}, 酒店已预订成功: {book_hotel_res}"


if __name__ == '__main__':
    agent = TravelAgent()
    res = asyncio.run(agent.execute("我在北京，帮我规划一次去巴黎的旅行"))
    print(res)
