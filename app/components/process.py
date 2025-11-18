import reflex as rx
from app.states.home_page_state import HomePageState


def process_step_card(step: rx.Var[dict], index: rx.Var[int]) -> rx.Component:
    return rx.el.div(
        rx.cond(
            index > 0,
            rx.el.div(
                class_name="hidden lg:block absolute top-1/2 right-full h-0.5 w-full -translate-y-1/2 bg-gray-200"
            ),
            None,
        ),
        rx.el.div(
            rx.el.span(index + 1, class_name="text-sm font-bold text-emerald-600"),
            class_name="absolute -top-3 -left-3 flex h-8 w-8 items-center justify-center rounded-full bg-emerald-100 border-2 border-white",
        ),
        rx.el.div(
            rx.icon(step["icon"].to(str), size=24, class_name="text-emerald-600 mb-4")
        ),
        rx.el.h3(step["title"], class_name="text-lg font-semibold text-gray-900 mb-2"),
        rx.el.p(step["description"], class_name="text-sm text-gray-600"),
        class_name="relative p-6 bg-white rounded-xl shadow-md border border-gray-100",
    )


def process_section() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.h2(
                "Your Adventure in 3 Simple Steps",
                class_name="text-3xl md:text-4xl font-bold text-gray-900 text-center",
            ),
            rx.el.p(
                "From inquiry to itinerary, we make planning your safari seamless.",
                class_name="mt-4 max-w-2xl mx-auto text-center text-lg text-gray-600",
            ),
            rx.el.div(
                rx.foreach(
                    HomePageState.process_steps,
                    lambda step, index: process_step_card(step, index),
                ),
                class_name="mt-16 grid grid-cols-1 lg:grid-cols-3 gap-8 lg:gap-16",
            ),
            class_name="max-w-5xl mx-auto px-4 sm:px-6 lg:px-8",
        ),
        class_name="py-16 sm:py-24 bg-gray-50",
    )