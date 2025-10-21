import re
from dataclasses import dataclass, field
from typing import Optional

@dataclass
class Product:
    name: str
    price_text: str
    rating_text: str
    image_url: str
    product_url: str

    @property
    def price_float(self) -> Optional[float]:
        try:
            if not isinstance(self.price_text, str):
                return None
            clean_price = self.price_text.replace("R$", "").strip().replace(".", "").replace(",", ".")
            return float(clean_price)
        except (ValueError, AttributeError):
            return None

    @property
    def rating_score(self) -> Optional[float]:
        try:
            if not isinstance(self.rating_text, str):
                return None
            match = re.search(r'(\d+\.?\d*)', self.rating_text)
            if match:
                return float(match.group(1))
            return None
        except (TypeError, AttributeError):
            return None

    def to_dict(self):
        return {
            "name": self.name,
            "price_text": self.price_text,
            "price_float": self.price_float,
            "rating_score": self.rating_score,
            "image_url": self.image_url,
            "product_url": self.product_url
        }