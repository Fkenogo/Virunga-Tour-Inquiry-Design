import reflex as rx
from typing import TypedDict, Literal, Optional
import json


class Package(TypedDict):
    name: str
    description: str
    price_note: str
    most_popular: bool


class InfoCard(TypedDict):
    icon: str
    label: str
    value: str


class FAQ(TypedDict):
    question: str
    answer: str


class Product(TypedDict):
    slug: str
    name: str
    tagline: str
    pricing: dict[str, int]
    packages: list[Package]
    info_cards: list[InfoCard]
    inclusions: list[str]
    exclusions: list[str]
    faqs: list[FAQ]
    related_experiences: list[str]


class ProductPageState(rx.State):
    """State for a single product page."""

    product: Product = {
        "slug": "gorilla-trekking",
        "name": "Gorilla Trekking",
        "tagline": "An unforgettable, face-to-face encounter with Rwanda's gentle giants.",
        "pricing": {"international": 1500, "resident": 500},
        "packages": [
            {
                "name": "Permit Only",
                "description": "Secure your trekking permit. You handle the rest.",
                "price_note": "Permit fee only",
                "most_popular": False,
            },
            {
                "name": "Complete 3-Day",
                "description": "Our all-inclusive package covering permits, transport, and lodging.",
                "price_note": "Includes permit + services",
                "most_popular": True,
            },
            {
                "name": "Extended Safari",
                "description": "Combine gorilla trekking with other parks and experiences.",
                "price_note": "Custom multi-day quote",
                "most_popular": False,
            },
        ],
        "info_cards": [
            {"icon": "user", "label": "Minimum Age", "value": "15 Years"},
            {"icon": "heart-pulse", "label": "Fitness Level", "value": "Moderate"},
            {"icon": "calendar", "label": "Best Months", "value": "Jun-Sep, Dec-Feb"},
        ],
        "inclusions": [
            "Permit",
            "Private 4x4",
            "English Speaking Guide",
            "Accommodation",
            "Meals",
            "Bottled Water",
        ],
        "exclusions": [
            "Flights",
            "Visa",
            "Travel Insurance",
            "Tips",
            "Personal Expenses",
        ],
        "faqs": [
            {
                "question": "How close do we get to the gorillas?",
                "answer": "Regulations require a minimum distance of 7 meters (about 23 feet) to protect the gorillas from human diseases and to ensure they are not disturbed.",
            },
            {
                "question": "What are the chances of seeing gorillas?",
                "answer": "The chances of seeing mountain gorillas are very high, over 98%. Trackers go ahead of the group to locate the gorilla families, so your guide knows where to take you.",
            },
            {
                "question": "How long is the trek?",
                "answer": "The trek can last anywhere from 1 to 6 hours, depending on the location of the gorilla family. The terrain can be challenging, involving steep slopes and dense vegetation.",
            },
        ],
        "related_experiences": ["Golden Monkey Trekking", "Dian Fossey Tomb Hike"],
    }
    pricing_mode: Literal["international", "resident"] = "international"
    active_package_tab: str = "Complete 3-Day"
    active_faq: Optional[int] = None
    _products_data: dict[str, Product] = {
        "gorilla-trekking": {
            "slug": "gorilla-trekking",
            "name": "Gorilla Trekking",
            "tagline": "An unforgettable, face-to-face encounter with Rwanda's gentle giants.",
            "pricing": {"international": 1500, "resident": 500},
            "packages": [
                {
                    "name": "Permit Only",
                    "description": "Secure your trekking permit. You handle the rest.",
                    "price_note": "Permit fee only",
                    "most_popular": False,
                },
                {
                    "name": "Complete 3-Day",
                    "description": "Our all-inclusive package covering permits, transport, and lodging.",
                    "price_note": "Includes permit + services",
                    "most_popular": True,
                },
                {
                    "name": "Extended Safari",
                    "description": "Combine gorilla trekking with other parks and experiences.",
                    "price_note": "Custom multi-day quote",
                    "most_popular": False,
                },
            ],
            "info_cards": [
                {"icon": "user", "label": "Minimum Age", "value": "15 Years"},
                {"icon": "heart-pulse", "label": "Fitness Level", "value": "Moderate"},
                {
                    "icon": "calendar",
                    "label": "Best Months",
                    "value": "Jun-Sep, Dec-Feb",
                },
            ],
            "inclusions": [
                "Permit",
                "Private 4x4",
                "English Speaking Guide",
                "Accommodation",
                "Meals",
                "Bottled Water",
            ],
            "exclusions": [
                "Flights",
                "Visa",
                "Travel Insurance",
                "Tips",
                "Personal Expenses",
            ],
            "faqs": [
                {
                    "question": "How close do we get to the gorillas?",
                    "answer": "Regulations require a minimum distance of 7 meters (about 23 feet) to protect the gorillas from human diseases and to ensure they are not disturbed.",
                },
                {
                    "question": "What are the chances of seeing gorillas?",
                    "answer": "The chances of seeing mountain gorillas are very high, over 98%. Trackers go ahead of the group to locate the gorilla families, so your guide knows where to take you.",
                },
                {
                    "question": "How long is the trek?",
                    "answer": "The trek can last anywhere from 1 to 6 hours, depending on the location of the gorilla family. The terrain can be challenging, involving steep slopes and dense vegetation.",
                },
            ],
            "related_experiences": ["Golden Monkey Trekking", "Dian Fossey Tomb Hike"],
        },
        "golden-monkey-trekking": {
            "slug": "golden-monkey-trekking",
            "name": "Golden Monkey Trekking",
            "tagline": "Track the vibrant and playful 'little primates' of the Virunga volcanoes.",
            "pricing": {"international": 100, "resident": 65},
            "packages": [
                {
                    "name": "Permit Only",
                    "description": "Secure your permit for a golden monkey trek. Ideal for those with their own transport.",
                    "price_note": "Permit fee only",
                    "most_popular": False,
                },
                {
                    "name": "Day Trip from Musanze",
                    "description": "A complete day trip package including permit, guide, and transport from Musanze.",
                    "price_note": "Includes permit + local transport",
                    "most_popular": True,
                },
            ],
            "info_cards": [
                {"icon": "user", "label": "Minimum Age", "value": "12 Years"},
                {"icon": "heart-pulse", "label": "Fitness Level", "value": "Easy"},
                {"icon": "clock", "label": "Duration", "value": "2-4 Hours"},
            ],
            "inclusions": ["Permit", "Guide"],
            "exclusions": ["Transport to park", "Accommodation", "Tips"],
            "faqs": [
                {
                    "question": "What makes golden monkeys unique?",
                    "answer": "Golden monkeys are a rare and endangered species, endemic to the high-altitude forests of the Virunga Mountains. Their bright golden-orange fur makes them a beautiful sight.",
                }
            ],
            "related_experiences": ["Gorilla Trekking", "Dian Fossey Tomb Hike"],
        },
        "chimpanzee-trekking": {
            "slug": "chimpanzee-trekking",
            "name": "Chimpanzee Trekking",
            "tagline": "Journey into the heart of Nyungwe Forest to meet our closest living relatives.",
            "pricing": {"international": 90, "resident": 60},
            "packages": [
                {
                    "name": "Permit Only",
                    "description": "Secure your chimpanzee trekking permit for Nyungwe National Park.",
                    "price_note": "Permit fee only",
                    "most_popular": False,
                },
                {
                    "name": "Nyungwe 2-Day Package",
                    "description": "A comprehensive package including transport from Kigali, 1 night lodging, and chimp permit.",
                    "price_note": "Includes permit, lodging & transport",
                    "most_popular": True,
                },
            ],
            "info_cards": [
                {"icon": "tree-pine", "label": "Location", "value": "Nyungwe Forest"},
                {
                    "icon": "heart-pulse",
                    "label": "Fitness Level",
                    "value": "Moderate to Hard",
                },
                {"icon": "clock-4", "label": "Start Time", "value": "5:00 AM"},
            ],
            "inclusions": ["Permit", "Guide"],
            "exclusions": ["Transport to park", "4x4 Vehicle (often needed)", "Tips"],
            "faqs": [
                {
                    "question": "Are chimpanzee sightings guaranteed?",
                    "answer": "While sightings are common, they are not guaranteed as chimpanzees are wild and move quickly through the forest. The early start time maximizes your chances.",
                }
            ],
            "related_experiences": ["Canopy Walk", "Colobus Monkey Trekking"],
        },
        "canopy-walk": {
            "slug": "canopy-walk",
            "name": "Canopy Walk",
            "tagline": "Gain a unique birds-eye perspective of the ancient Nyungwe rainforest.",
            "pricing": {"international": 60, "resident": 50},
            "packages": [
                {
                    "name": "Walk-in Ticket",
                    "description": "Purchase your ticket for the famous canopy walk experience.",
                    "price_note": "Ticket fee only",
                    "most_popular": True,
                }
            ],
            "info_cards": [
                {"icon": "tree-pine", "label": "Location", "value": "Nyungwe Forest"},
                {"icon": "arrow-up-down", "label": "Height", "value": "70 Meters"},
                {"icon": "ruler", "label": "Length", "value": "160 Meters"},
            ],
            "inclusions": ["Ticket", "Guide"],
            "exclusions": ["Transport to Uwinka Center", "Park Entry Fees"],
            "faqs": [
                {
                    "question": "Is the canopy walk scary?",
                    "answer": "The bridge is very sturdy and safe. While those with a strong fear of heights might find it challenging, most find it to be an exhilarating and beautiful experience.",
                }
            ],
            "related_experiences": ["Chimpanzee Trekking", "Colobus Monkey Trekking"],
        },
        "dian-fossey-tomb-hike": {
            "slug": "dian-fossey-tomb-hike",
            "name": "Dian Fossey Tomb Hike",
            "tagline": "A pilgrimage to the legacy of a primatology pioneer.",
            "pricing": {"international": 75, "resident": 60},
            "packages": [
                {
                    "name": "Hike Permit",
                    "description": "Secure your permit for this historic and educational hike.",
                    "price_note": "Permit fee only",
                    "most_popular": True,
                }
            ],
            "info_cards": [
                {"icon": "mountain", "label": "Location", "value": "Volcanoes NP"},
                {
                    "icon": "heart-pulse",
                    "label": "Fitness Level",
                    "value": "Moderate to Hard",
                },
                {"icon": "clock", "label": "Duration", "value": "3-5 Hours"},
            ],
            "inclusions": ["Permit", "Guide"],
            "exclusions": ["Transport to park", "Accommodation"],
            "faqs": [
                {
                    "question": "Will we see gorillas on this hike?",
                    "answer": "It is possible to encounter gorillas, but it is not the purpose of the hike and sightings are not guaranteed. The hike focuses on the history of gorilla conservation.",
                }
            ],
            "related_experiences": ["Gorilla Trekking", "Golden Monkey Trekking"],
        },
        "colobus-monkey-trekking": {
            "slug": "colobus-monkey-trekking",
            "name": "Colobus Monkey Trekking",
            "tagline": "Witness Africa's largest troops of Angolan colobus monkeys in Nyungwe.",
            "pricing": {"international": 40, "resident": 30},
            "packages": [
                {
                    "name": "Trekking Permit",
                    "description": "Secure your permit to see the incredible colobus monkey troops.",
                    "price_note": "Permit fee only",
                    "most_popular": True,
                }
            ],
            "info_cards": [
                {"icon": "users", "label": "Group Size", "value": "Up to 400"},
                {"icon": "heart-pulse", "label": "Fitness Level", "value": "Easy"},
                {"icon": "tree-pine", "label": "Location", "value": "Nyungwe Forest"},
            ],
            "inclusions": ["Permit", "Guide"],
            "exclusions": ["Transport to park", "Accommodation"],
            "faqs": [
                {
                    "question": "How is this different from other monkey treks?",
                    "answer": "The sheer size of the Angolan colobus monkey troops is astounding. Seeing hundreds of these black and white primates moving through the trees is a unique and unforgettable sight.",
                }
            ],
            "related_experiences": ["Chimpanzee Trekking", "Canopy Walk"],
        },
    }

    @rx.var
    def current_price(self) -> str:
        if not self.product:
            return ""
        price = self.product["pricing"][self.pricing_mode]
        return f"${price}"

    @rx.var
    def product_name(self) -> str:
        return self.product["name"] if self.product else ""

    @rx.var
    async def related_products(self) -> list[dict]:
        from app.states.home_page_state import HomePageState

        if not self.product:
            return []
        home_page_state = await self.get_state(HomePageState)
        related_names = self.product["related_experiences"]
        return home_page_state._get_experiences_by_titles(related_names)

    @rx.event
    def load_product(self):
        """Load product data based on the page slug."""
        path = self.router.page.path
        slug = path.strip("/")
        if slug in self._products_data:
            self.product = self._products_data[slug]
            popular_package = next(
                (p for p in self.product.get("packages", []) if p.get("most_popular")),
                None,
            )
            if popular_package:
                self.active_package_tab = popular_package["name"]
            elif self.product.get("packages"):
                self.active_package_tab = self.product["packages"][0]["name"]
        else:
            self.product = self._products_data["gorilla-trekking"]
            self.active_package_tab = "Complete 3-Day"
        self.active_faq = None
        self.pricing_mode = "international"

    @rx.event
    def set_pricing_mode(self, mode: Literal["international", "resident"]):
        """Set the pricing mode."""
        self.pricing_mode = mode

    @rx.event
    def set_active_package_tab(self, tab_name: str):
        """Set the active package tab."""
        self.active_package_tab = tab_name

    @rx.event
    def toggle_faq(self, index: int):
        """Toggle an FAQ item."""
        if self.active_faq == index:
            self.active_faq = None
        else:
            self.active_faq = index