import reflex as rx
from app.states.home_page_state import HomePageState
from app.states.product_page_state import ProductPageState
from app.components.navigation import navbar
from app.components.hero import hero_section
from app.components.experiences import experiences_section
from app.components.value_props import value_props_section
from app.components.process import process_section
from app.components.footer import footer
from app.pages.product_page import product_page


def index() -> rx.Component:
    return rx.el.main(
        navbar(),
        hero_section(),
        experiences_section(),
        value_props_section(),
        process_section(),
        footer(),
        class_name="font-['Inter'] bg-white",
    )


app = rx.App(
    theme=rx.theme(appearance="light"),
    head_components=[
        rx.el.link(rel="preconnect", href="https://fonts.googleapis.com"),
        rx.el.link(rel="preconnect", href="https://fonts.gstatic.com", cross_origin=""),
        rx.el.link(
            href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap",
            rel="stylesheet",
        ),
    ],
)
app.add_page(index, route="/")
app.add_page(
    product_page, route="/gorilla-trekking", on_load=ProductPageState.load_product
)
app.add_page(
    product_page, route="/golden-monkey-trekking", on_load=ProductPageState.load_product
)
app.add_page(
    product_page, route="/chimpanzee-trekking", on_load=ProductPageState.load_product
)
app.add_page(
    product_page,
    route="/colobus-monkey-trekking",
    on_load=ProductPageState.load_product,
)
app.add_page(product_page, route="/canopy-walk", on_load=ProductPageState.load_product)
app.add_page(
    product_page, route="/dian-fossey-tomb-hike", on_load=ProductPageState.load_product
)
from app.pages.inquiry_confirmation import inquiry_confirmation

app.add_page(inquiry_confirmation, route="/thank-you")