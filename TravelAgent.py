"""
旅游AI助手（A2A客户端）
"""
import asyncio

from a2a.client import A2ACardResolver, ClientConfig, ClientFactory, create_text_message_object
from a2a.types import TransportProtocol, Message, TaskArtifactUpdateEvent
from httpx import AsyncClient, Timeout

# HTTP 超时配置（用于访问 A2A 服务器）
timeout_config = Timeout(
    timeout=120,  # 整体超时
    connect=10.0,  # 连接超时
    read=120,  # 读取超时
    write=10.0,  # 写入超时
    pool=5.0  # 连接池超时
)

# A2A 智能体卡片地址
base_url = "http://127.0.0.1:28011"


class TravelAgent:

    async def execute(self, query):
        """处理用户的问题"""
        book_flight_res = ""

        async with AsyncClient(timeout=timeout_config) as httpx_client:
            # 创建 A2A 卡片解析器
            resolver = A2ACardResolver(httpx_client=httpx_client, base_url=base_url)
            #             # 获取智能体卡片
            agent_card = await resolver.get_agent_card()

            # A2A 客户端配置：支持 JSON-RPC 协议
            config = ClientConfig(
                httpx_client=httpx_client,
                supported_transports=[TransportProtocol.jsonrpc],
            )

            # 基于 config 创建 A2A 客户端工厂
            factory = ClientFactory(config)

            # 根据智能体卡片创建 A2A 客户端
            a2a_client = factory.create(agent_card)

            # 创建标准文本消息对象（A2A 协议格式）
            message_object = create_text_message_object(content=query)

            chunks = []
            # 向 A2A 服务器发送消息
            response = a2a_client.send_message(message_object)
            async for event in response:
                # 遍历响应对象，服务端是非流式输出，返回的是message对象，从message对象中获取文本内容
                if isinstance(event, Message):
                    book_flight_res = event.parts[0].root.text

                # 流式输出的是tuple类型，(`Task`,`Update`)
                if isinstance(event, tuple):
                    update_event = event[1]
                    if isinstance(update_event, TaskArtifactUpdateEvent):
                        text = update_event.artifact.parts[0].root.text
                        # print(text)
                        chunks.append(text)
        if chunks:
            book_flight_res = "".join(chunks)
        book_hotel_res = "北京到巴黎，入住时间是：2021-01-01，退房时间是：2021-01-05，酒店价格是：5000元"

        return f"好的，机票已预定成功: {book_flight_res}, 酒店已预订成功: {book_hotel_res}"


if __name__ == '__main__':
    agent = TravelAgent()
    res = asyncio.run(agent.execute("我在北京，帮我规划一次去巴黎的旅行"))
    print(res)
