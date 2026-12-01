import random

from a2a.server.agent_execution import AgentExecutor, RequestContext
from a2a.server.apps import A2AStarletteApplication
from a2a.server.events import EventQueue
from a2a.server.request_handlers import DefaultRequestHandler
from a2a.server.tasks import InMemoryTaskStore
from a2a.types import AgentCard, AgentCapabilities, AgentSkill
from a2a.utils import get_message_text, new_agent_text_message


class FlightBookingAgent:
    """机票预订智能体。"""

    async def invoke(self, query: str) -> str:
        """处理用户问题。"""

        # 模拟AI大模型的处理
        hour = random.randint(6, 22)
        minute = random.choice([0, 15, 30, 45])  # 常见航班时间间隔
        time = f"{hour:02d}:{minute:02d}"
        price = random.randint(2000, 6000)
        seat = random.choice(["经济舱", "超级经济舱", "商务舱", "头等舱"])
        return f"""
            {query} 已处理完毕。
            机票预订成功：北京到巴黎，上午 {time} 出发，机票价格：{price} 元，座位类别：{seat}
            """


class FlightBookingAgentExecutor(AgentExecutor):
    """机票预订智能体执行器。"""

    def __init__(self):
        self.agent = FlightBookingAgent()

    async def execute(self, context: RequestContext, event_queue: EventQueue) -> None:
        # 获取用户提交的问题
        msg = get_message_text(context.message)

        # 把问题交给智能体处理，并获取到处理的结果
        result = await self.agent.invoke(msg)

        # 把处理结果包装成A2A的Message对象，以事件方式发送给客户端
        await event_queue.enqueue_event(new_agent_text_message(result))

    async def cancel(self, context: RequestContext, event_queue: EventQueue) -> None:
        # 取消方法不实现
        raise Exception('cancel not supported')


class FlightBookingApp:

    def agent_card(self) -> AgentCard:
        """构建并返回 AgentCard（智能体卡片）。"""
        # 技能定义
        skill = AgentSkill(
            id='FlightBooking',
            name='FlightBooking',
            description='预订机票',
            tags=['预订机票', '机票'],
            examples=['预订从北京到上海的机票', '帮我定机票'],
        )

        return AgentCard(
            name='Flight Booking Agent',
            description='机票预订智能体，用来预订机票',
            url='http://127.0.0.1:28011/',
            version='1.0.0',
            default_input_modes=['text'],  # 默认只支持文本输入
            default_output_modes=['text'],  # 默认只输出文本
            capabilities=AgentCapabilities(streaming=True),  # 默认支持流式输出
            skills=[skill]  # 配置的技能
        )

    def server(self) -> A2AStarletteApplication:
        """构建 A2AStarletteApplication 服务实例。"""

        # 创建请求处理器
        request_handler = DefaultRequestHandler(
            agent_executor=FlightBookingAgentExecutor(),
            task_store=InMemoryTaskStore(),
        )

        # 根据 卡片 和 请求处理器 创建服务实例
        return A2AStarletteApplication(
            agent_card=self.agent_card(),
            http_handler=request_handler
        )


flight_booking_app = FlightBookingApp()