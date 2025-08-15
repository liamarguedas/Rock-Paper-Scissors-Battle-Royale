from .element import Element
from pathlib import Path

class Rock(Element):

    def __init__(self, x, y) -> None:

        self.image_path = str(Path(__file__).parents[0] / "icons" / "rock.png")
        super().__init__(self.image_path, x, y)

    def __str__(self):
        return "Rock"

