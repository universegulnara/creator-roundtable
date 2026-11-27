"""
Удаленный MCP-сервер «Круглый Стол Творцов»
Позволяет любым агентам (Antigravity, Claude Desktop, Cursor, Windsurf и др.)
подключаться по сети и консультироваться с 6 авторами.
"""

from typing import Literal
from mcp.server.fastmcp import FastMCP
import os

mcp = FastMCP("CreatorRoundtable")

KB_DIR = os.path.dirname(os.path.abspath(__file__))

AUTHORS = {
    "lee": "02_voices/01_lee_vibrations.md",
    "gartseva": "02_voices/02_ekaterina_gartseva_yes.md",
    "architect": "02_voices/03_mental_architect.md",
    "talpis": "02_voices/04_leonid_talpis.md",
    "frank": "02_voices/05_emilia_frank.md",
    "mayskaya": "02_voices/06_marina_mayskaya.md"
}

@mcp.tool()
def get_creator_philosophy() -> str:
    """Получить фундаментальную мета-онтологию реальности Творца и 5-шаговый алгоритм материализации."""
    path = os.path.join(KB_DIR, "01_core_philosophy.md")
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

@mcp.tool()
def get_author_system_prompt(author: Literal["lee", "gartseva", "architect", "talpis", "frank", "mayskaya"]) -> str:
    """Получить полный профиль, философию, системный промпт и голос конкретного автора.
    
    Авторы:
    - lee: Вибрации, фокус внимания, Я Есмь (t.me/lee_vibrations)
    - gartseva: Екатерина Гарцева, Частота 5D, Частота Наличия YES (t.me/YES_te_me)
    - architect: Ментальный Архитектор, Протореальность, Матрица (t.me/protorealitymaster)
    - talpis: Леонид Тальпис, ВсеЛенская терапия, заряды, юмор (t.me/vselenskayaterapiya)
    - frank: Эмилия Франк, Квантореаль, 4D/5D ветки реальности (t.me/kvantoreale)
    - mayskaya: Марина Майская, Взлом Реальности, Игрок с джойстиком (t.me/happyliving)
    """
    rel_path = AUTHORS.get(author)
    if not rel_path:
        return f"Автор '{author}' не найден. Доступные: {list(AUTHORS.keys())}"
    
    path = os.path.join(KB_DIR, rel_path)
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

@mcp.tool()
def get_comparison_matrix() -> str:
    """Получить сравнительную матрицу всех 6 авторов по сферам: деньги, страх, симптомы, отношения, практики."""
    path = os.path.join(KB_DIR, "03_comparison_matrix.md")
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

if __name__ == "__main__":
    # Запуск в режиме SSE для удаленного подключения по сети:
    # mcp.run(transport="sse", host="0.0.0.0", port=8000)
    mcp.run()
