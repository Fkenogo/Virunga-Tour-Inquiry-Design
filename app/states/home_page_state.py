import reflex as rx
from typing import TypedDict


class Experience(TypedDict):
    icon: str
    title: str
    price: str
    description: str
    featured: bool
    href: str


class ValueProp(TypedDict):
    icon: str
    title: str
    description: str


class ProcessStep(TypedDict):
    icon: str
    title: str
    description: str


class NavLink(TypedDict):
    name: str
    href: str


class HomePageState(rx.State):
    """State for the homepage."""

    show_mobile_menu: bool = False
    nav_links: list[NavLink] = [
        {"name": "Home", "href": "/"},
        {"name": "About", "href": "#"},
        {"name": "Contact", "href": "#"},
    ]
    experiences_dropdown: list[NavLink] = [
        {"name": "Gorilla Trekking", "href": "/gorilla-trekking"},
        {"name": "Golden Monkey Trekking", "href": "/golden-monkey-trekking"},
        {"name": "Chimpanzee Trekking", "href": "/chimpanzee-trekking"},
        {"name": "Colobus Monkey Trekking", "href": "/colobus-monkey-trekking"},
        {"name": "Canopy Walk", "href": "/canopy-walk"},
        {"name": "Dian Fossey Tomb Hike", "href": "/dian-fossey-tomb-hike"},
    ]
    experience_cards: list[Experience] = [
        {
            "icon": "mountain",
            "title": "Gorilla Trekking",
            "price": "From $200",
            "description": "An unforgettable encounter with Rwanda's majestic mountain gorillas.",
            "featured": True,
            "href": "/gorilla-trekking",
        },
        {
            "icon": "paw-print",
            "title": "Golden Monkey Trekking",
            "price": "$100",
            "description": "Track the vibrant and playful golden monkeys in their natural habitat.",
            "featured": False,
            "href": "/golden-monkey-trekking",
        },
        {
            "icon": "banana",
            "title": "Chimpanzee Trekking",
            "price": "From $25",
            "description": "Journey into Nyungwe Forest to observe our closest living relatives.",
            "featured": False,
            "href": "/chimpanzee-trekking",
        },
        {
            "icon": "leaf",
            "title": "Colobus Monkey Trekking",
            "price": "From $5",
            "description": "Witness Africa's largest troops of Angolan colobus monkeys.",
            "featured": False,
            "href": "/colobus-monkey-trekking",
        },
        {
            "icon": "tree-pine",
            "title": "Canopy Walk",
            "price": "$40",
            "description": "Experience a unique perspective of the rainforest from above.",
            "featured": False,
            "href": "/canopy-walk",
        },
        {
            "icon": "footprints",
            "title": "Dian Fossey Tomb Hike",
            "price": "$75",
            "description": "A tribute to the life and work of the world-renowned primatologist.",
            "featured": False,
            "href": "/dian-fossey-tomb-hike",
        },
    ]
    value_props: list[ValueProp] = [
        {
            "icon": "users",
            "title": "Small Team, Personal Service",
            "description": "We're a dedicated local team, ensuring your Rwandan adventure is tailored perfectly to you.",
        },
        {
            "icon": "shield-check",
            "title": "Direct RDB Coordination",
            "description": "As a licensed tour operator, we work directly with the Rwanda Development Board for seamless permit booking.",
        },
        {
            "icon": "award",
            "title": "Premium Experience, Mid-Range Pricing",
            "description": "Enjoy premium service and accommodations without the luxury price tag. We deliver exceptional value.",
        },
    ]
    process_steps: list[ProcessStep] = [
        {
            "icon": "calendar-days",
            "title": "Tell Us Your Dates",
            "description": "Share your preferred travel dates and interests with us through our simple inquiry form.",
        },
        {
            "icon": "check-circle-2",
            "title": "We Check & Confirm",
            "description": "Our team will verify permit availability and accommodation options for your chosen dates.",
        },
        {
            "icon": "mail",
            "title": "Receive Custom Quote",
            "description": "You'll receive a detailed, no-obligation safari proposal and quote within 24 hours.",
        },
    ]

    @rx.event
    def toggle_mobile_menu(self):
        """Toggle the mobile menu."""
        self.show_mobile_menu = not self.show_mobile_menu

    def _get_experiences_by_titles(self, titles: list[str]) -> list[Experience]:
        """Helper to get experience cards by a list of titles."""
        return [exp for exp in self.experience_cards if exp["title"] in titles]