import reflex as rx
from app.states.home_page_state import HomePageState


def value_prop_card(prop: rx.Var[dict]) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon(prop["icon"], size=28, class_name="text-emerald-600"),
            class_name="flex items-center justify-center w-14 h-14 bg-emerald-100 rounded-xl mb-5",
        ),
        rx.el.h3(prop["title"], class_name="text-lg font-semibold text-gray-900 mb-2"),
        rx.el.p(prop["description"], class_name="text-sm text-gray-600"),
        class_name="text-center",
    )


def value_props_section() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.h2(
                    "Why Virunga Expedition Tours?",
                    class_name="text-3xl md:text-4xl font-bold text-gray-900 text-center",
                ),
                rx.el.p(
                    "We combine local expertise with a commitment to exceptional service.",
                    class_name="mt-4 max-w-2xl mx-auto text-center text-lg text-gray-600",
                ),
                rx.el.div(
                    rx.foreach(HomePageState.value_props, value_prop_card),
                    class_name="mt-12 grid grid-cols-1 md:grid-cols-3 gap-x-8 gap-y-10",
                ),
                class_name="max-w-5xl mx-auto",
            ),
            class_name="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8",
        ),
        class_name="py-16 sm:py-24 bg-white",
    )