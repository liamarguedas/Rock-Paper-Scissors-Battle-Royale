from .element import Element
from pathlib import Path

class Scissor(Element):

    def __init__(self, x, y) -> None:
        self.image_path = str(Path(__file__).parents[0] / "icons" / "scissor.png")
        super().__init__(self.image_path, x, y)

    def __str__(self):
        return "Scissor"

