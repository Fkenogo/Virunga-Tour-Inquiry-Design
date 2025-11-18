import reflex as rx
from app.states.home_page_state import HomePageState


def experience_card(card: rx.Var[dict]) -> rx.Component:
    return rx.el.div(
        rx.cond(
            card["featured"],
            rx.el.div(
                "Most Popular",
                class_name="absolute top-0 right-0 mt-4 mr-4 bg-emerald-100 text-emerald-800 text-xs font-bold px-3 py-1 rounded-full",
            ),
            None,
        ),
        rx.el.div(
            rx.icon(card["icon"].to(str), size=32, class_name="text-emerald-600"),
            class_name="flex items-center justify-center w-16 h-16 bg-emerald-100 rounded-full mb-6",
        ),
        rx.el.h3(card["title"], class_name="text-xl font-semibold text-gray-900 mb-2"),
        rx.el.p(card["price"], class_name="text-lg font-bold text-emerald-700 mb-3"),
        rx.el.p(card["description"], class_name="text-sm text-gray-600 mb-6 flex-grow"),
        rx.el.a(
            "Learn More & Inquire",
            href=card["href"],
            class_name="inline-flex items-center justify-center w-full px-4 py-2 text-sm font-medium text-emerald-700 bg-emerald-100 rounded-lg hover:bg-emerald-200 transition-colors",
        ),
        class_name=rx.cond(
            card["featured"],
            "relative col-span-1 md:col-span-2 lg:col-span-1 lg:row-span-2 flex flex-col p-6 bg-white rounded-2xl shadow-lg border border-emerald-200 transform transition-all duration-300 hover:-translate-y-1 hover:shadow-2xl",
            "relative flex flex-col p-6 bg-white rounded-2xl shadow-md border border-gray-100 transform transition-all duration-300 hover:-translate-y-1 hover:shadow-xl",
        ),
    )


def experiences_section() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.h2(
                "Our Signature Experiences",
                class_name="text-3xl md:text-4xl font-bold text-gray-900 text-center",
            ),
            rx.el.p(
                "Curated wildlife adventures that showcase the very best of Rwanda.",
                class_name="mt-4 max-w-2xl mx-auto text-center text-lg text-gray-600",
            ),
            rx.el.div(
                rx.foreach(HomePageState.experience_cards, experience_card),
                class_name="mt-12 grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8",
            ),
            class_name="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8",
        ),
        class_name="py-16 sm:py-24 bg-gray-50",
    )