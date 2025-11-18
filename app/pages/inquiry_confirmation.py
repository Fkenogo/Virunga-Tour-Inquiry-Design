import reflex as rx
from app.components.navigation import navbar
from app.components.footer import footer
from app.components.whatsapp_button import whatsapp_button


def confirmation_step(icon: str, title: str, description: str) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon(icon, size=24, class_name="text-emerald-600"),
            class_name="flex items-center justify-center w-12 h-12 bg-emerald-100 rounded-full mb-4",
        ),
        rx.el.h3(title, class_name="text-lg font-semibold text-gray-900"),
        rx.el.p(description, class_name="mt-1 text-sm text-gray-600"),
        class_name="text-center",
    )


def inquiry_confirmation() -> rx.Component:
    return rx.el.div(
        navbar(),
        whatsapp_button(),
        rx.el.main(
            rx.el.div(
                rx.el.div(
                    rx.icon(
                        "square_check", size=48, class_name="text-emerald-500 mx-auto"
                    ),
                    rx.el.h1(
                        "Thank You for Your Inquiry!",
                        class_name="mt-4 text-3xl md:text-4xl font-bold text-gray-900 tracking-tight text-center max-w-2xl mx-auto",
                    ),
                    rx.el.p(
                        "We've received your request and our team is already on it. You can expect a personalized quote within 24 hours.",
                        class_name="mt-4 max-w-xl mx-auto text-lg text-gray-600 text-center",
                    ),
                ),
                rx.el.div(
                    rx.el.div(
                        rx.el.h2(
                            "What Happens Next?",
                            class_name="text-2xl font-semibold text-gray-900 text-center",
                        ),
                        rx.el.div(
                            confirmation_step(
                                "user-check",
                                "Review & Availability Check",
                                "Our safari expert reviews your request and checks permit/lodge availability.",
                            ),
                            confirmation_step(
                                "file-text",
                                "Custom Itinerary & Quote",
                                "We craft a detailed day-by-day itinerary and transparent quote for you.",
                            ),
                            confirmation_step(
                                "mail",
                                "Receive Your Proposal",
                                "Your personalized proposal will be sent to your email address.",
                            ),
                            class_name="mt-8 grid grid-cols-1 md:grid-cols-3 gap-8",
                        ),
                        class_name="w-full max-w-4xl mx-auto",
                    ),
                    class_name="mt-16 py-16 bg-gray-50 rounded-2xl",
                ),
                rx.el.div(
                    rx.el.a(
                        "Browse More Experiences",
                        href="/",
                        class_name="inline-flex items-center justify-center px-6 py-3 text-base font-medium text-white bg-emerald-600 border border-transparent rounded-md shadow-sm hover:bg-emerald-700",
                    ),
                    rx.el.a(
                        rx.icon("message-circle", class_name="mr-2"),
                        "Chat on WhatsApp",
                        href="https://wa.me/250788000000",
                        target="_blank",
                        class_name="inline-flex items-center justify-center px-6 py-3 text-base font-medium text-emerald-700 bg-emerald-100 border border-transparent rounded-md hover:bg-emerald-200",
                    ),
                    class_name="mt-12 flex flex-col sm:flex-row items-center justify-center gap-4",
                ),
                class_name="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-16 sm:py-24",
            )
        ),
        footer(),
        class_name="bg-white font-['Inter']",
    )