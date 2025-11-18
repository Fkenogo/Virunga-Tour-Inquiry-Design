import reflex as rx
from app.components.whatsapp_button import whatsapp_button


def hero_section() -> rx.Component:
    return rx.el.section(
        whatsapp_button(),
        rx.el.div(
            class_name="absolute inset-0 bg-gradient-to-t from-black/60 to-black/20"
        ),
        rx.el.div(
            rx.el.div(
                rx.el.h1(
                    "Rwanda's Premier Wildlife Experiences",
                    class_name="text-4xl md:text-6xl font-bold text-white tracking-tight text-center",
                ),
                rx.el.p(
                    "Trusted partner for gorilla trekking, primate encounters, and immersive safari adventures.",
                    class_name="mt-4 max-w-2xl text-lg md:text-xl text-gray-200 text-center",
                ),
                rx.el.div(
                    rx.el.a(
                        "Plan My Rwanda Safari",
                        href="#",
                        class_name="inline-flex items-center justify-center px-8 py-3 text-base font-medium text-white bg-emerald-600 border border-transparent rounded-md shadow-lg hover:bg-emerald-700 transition-transform hover:scale-105",
                    ),
                    rx.el.a(
                        "Check Availability",
                        href="#",
                        class_name="inline-flex items-center justify-center px-8 py-3 text-base font-medium text-gray-800 bg-white border border-transparent rounded-md shadow-lg hover:bg-gray-100 transition-transform hover:scale-105",
                    ),
                    class_name="mt-10 flex flex-col sm:flex-row items-center justify-center gap-4",
                ),
                rx.el.div(
                    rx.el.div(
                        rx.icon(
                            "shield-check", size=20, class_name="text-emerald-400 mr-2"
                        ),
                        rx.el.span(
                            "RDB Licensed", class_name="text-sm font-medium text-white"
                        ),
                        class_name="flex items-center",
                    ),
                    rx.el.div(class_name="h-4 w-px bg-gray-500 mx-4"),
                    rx.el.div(
                        rx.icon(
                            "message-circle",
                            size=20,
                            class_name="text-emerald-400 mr-2",
                        ),
                        rx.el.span(
                            "24hr Response", class_name="text-sm font-medium text-white"
                        ),
                        class_name="flex items-center",
                    ),
                    class_name="mt-12 flex justify-center items-center",
                ),
            ),
            rx.el.div(
                rx.icon("arrow-down", class_name="text-white/70 animate-bounce"),
                class_name="absolute bottom-10 left-1/2 -translate-x-1/2",
            ),
            class_name="relative z-10 flex flex-col items-center justify-center h-full text-center px-4",
        ),
        class_name="relative flex items-center justify-center h-[80vh] bg-cover bg-center bg-no-repeat",
        style={"background_image": "url('/placeholder.svg')"},
    )