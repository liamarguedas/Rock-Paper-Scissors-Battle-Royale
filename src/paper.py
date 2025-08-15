from .element import Element

from pathlib import Path

class Paper(Element):

    def __init__(self, x, y) -> None:
        self.image_path = str(Path(__file__).parents[0] / "icons" / "paper.png")
        super().__init__(self.image_path, x, y)

    def __str__(self):
        return "Paper"


