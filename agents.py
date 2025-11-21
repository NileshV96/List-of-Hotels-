# agents.py

from typing import Any, Dict
from tools import HotelTool

# -------------------- Memory --------------------
class Memory:
    def __init__(self):
        self.history = []

    def add(self, query: str, response: Any):
        self.history.append({"query": query, "response": response})

    def get_history(self):
        return self.history

# -------------------- Goal Interpreter --------------------
class GoalInterpreter:
    @staticmethod
    def interpret(query: str) -> Dict[str, str]:
        query_lower = query.lower()
        if "3-star" in query_lower or "3 star" in query_lower:
            category = "3-star"
        elif "4-star" in query_lower or "4 star" in query_lower:
            category = "4-star"
        elif "5-star" in query_lower or "5 star" in query_lower:
            category = "5-star"
        else:
            category = "3-star"  # default
        return {"category": category, "intent": "hotel_info"}

# -------------------- Planner --------------------
class Planner:
    def __init__(self, tools: Dict[str, Any]):
        self.tools = tools

    def plan(self, goal: Dict[str, str]) -> Any:
        category = goal["category"]
        return self.tools.get(category)

# -------------------- Orchestrator --------------------
class Orchestrator:
    def __init__(self, memory: Memory):
        self.memory = memory

    def execute(self, tool: Any, query: str) -> Dict[str, Any]:
        response = tool.answer_query(query)
        self.memory.add(query, response)
        return {"tool_used": tool.__class__.__name__, "response": response}

# -------------------- Hotel Agent --------------------
class HotelAgent:
    def __init__(self):
        # Initialize tools for each rating
        self.tools = {
            "3-star": HotelTool(3),
            "4-star": HotelTool(4),
            "5-star": HotelTool(5)
        }
        self.memory = Memory()
        self.interpreter = GoalInterpreter()
        self.planner = Planner(self.tools)
        self.orchestrator = Orchestrator(self.memory)

    def handle_query(self, query: str) -> Dict[str, Any]:
        goal = self.interpreter.interpret(query)
        tool = self.planner.plan(goal)
        return self.orchestrator.execute(tool, query)
