import reflex as rx


def footer() -> rx.Component:
    return rx.el.footer(
        rx.el.div(
            rx.el.div(
                rx.el.h3(
                    "Virunga Expedition Tours",
                    class_name="text-lg font-semibold text-white",
                ),
                rx.el.p(
                    "Your gateway to Rwanda's natural wonders.",
                    class_name="mt-2 text-sm text-gray-300",
                ),
                rx.el.div(
                    rx.el.a(
                        rx.icon("twitter", class_name="text-gray-400 hover:text-white"),
                        href="#",
                    ),
                    rx.el.a(
                        rx.icon(
                            "instagram", class_name="text-gray-400 hover:text-white"
                        ),
                        href="#",
                    ),
                    rx.el.a(
                        rx.icon(
                            "facebook", class_name="text-gray-400 hover:text-white"
                        ),
                        href="#",
                    ),
                    class_name="mt-4 flex space-x-4",
                ),
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.h3(
                        "Quick Links",
                        class_name="text-sm font-semibold text-gray-200 tracking-wider uppercase",
                    ),
                    rx.el.ul(
                        rx.el.li(
                            rx.el.a(
                                "About Us",
                                href="#",
                                class_name="text-sm text-gray-300 hover:text-white",
                            )
                        ),
                        rx.el.li(
                            rx.el.a(
                                "Contact",
                                href="#",
                                class_name="text-sm text-gray-300 hover:text-white",
                            )
                        ),
                        rx.el.li(
                            rx.el.a(
                                "FAQs",
                                href="#",
                                class_name="text-sm text-gray-300 hover:text-white",
                            )
                        ),
                        class_name="mt-4 space-y-2",
                    ),
                ),
                rx.el.div(
                    rx.el.h3(
                        "Contact",
                        class_name="text-sm font-semibold text-gray-200 tracking-wider uppercase",
                    ),
                    rx.el.ul(
                        rx.el.li(
                            rx.el.p(
                                "info@virungaexpeditiontours.com",
                                class_name="text-sm text-gray-300",
                            )
                        ),
                        rx.el.li(
                            rx.el.p(
                                "+250 788 000 000", class_name="text-sm text-gray-300"
                            )
                        ),
                        class_name="mt-4 space-y-2",
                    ),
                ),
            ),
            class_name="grid grid-cols-1 md:grid-cols-3 gap-8",
        ),
        rx.el.div(
            rx.el.p(
                "© 2024 Virunga Expedition Tours. All rights reserved.",
                class_name="text-sm text-gray-400",
            ),
            class_name="mt-12 pt-8 border-t border-gray-700 text-center",
        ),
        class_name="bg-gray-900 text-white py-12 px-4 sm:px-6 lg:px-8",
    )