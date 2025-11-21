# tools.py

from typing import Dict, Any, List
from hotel_pdf_loader import load_hotel_data

# -------------------- Base MCP Tool --------------------
class MCPTool:
    tool_name: str = "base_tool"
    tool_description: str = "Base MCP Tool. Override this in child class."
    input_schema: Dict[str, str] = {"query": "str"}

    def answer_query(self, query: str) -> Dict[str, Any]:
        raise NotImplementedError("Subclasses must implement this method")

# -------------------- Hotel Tool (Generic for all ratings) --------------------
class HotelTool(MCPTool):
    tool_name = "hotel_tool"
    tool_description = "Returns hotel info based on query."

    def __init__(self, rating: int):
        self.rating = rating
        self.hotels = load_hotel_data()

    def answer_query(self, query: str) -> Dict[str, Any]:
        """
        Filter hotels by star rating and city from query
        """
        query_lower = query.lower()
        city = None
        for hotel in self.hotels:
            if hotel["city"].lower() in query_lower:
                city = hotel["city"]
                break

        filtered = [
            h for h in self.hotels 
            if h["rating"] == self.rating and (city is None or h["city"] == city)
        ]

        return {
            "hotels": filtered,
            "note": f"Filtered {self.rating}-star hotels for city '{city}'" if city else f"{self.rating}-star hotels"
        }
