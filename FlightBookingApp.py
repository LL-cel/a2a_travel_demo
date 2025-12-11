from a2a.server.apps import A2AStarletteApplication
from a2a.types import AgentCard


class FlightBookingApp:

    def agent_card(self) -> AgentCard:
        """构建并返回 AgentCard（智能体卡片）。"""
        pass

    def server(self) -> A2AStarletteApplication:
        """构建 A2AStarletteApplication 服务实例。"""
        pass

flight_booking_app = FlightBookingApp()