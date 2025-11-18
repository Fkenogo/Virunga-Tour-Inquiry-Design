import reflex as rx
from app.states.home_page_state import HomePageState


def nav_link(text: str, href: str) -> rx.Component:
    return rx.el.a(
        text,
        href=href,
        class_name="text-sm font-medium text-gray-600 hover:text-emerald-700 transition-colors",
    )


def desktop_nav() -> rx.Component:
    return rx.el.nav(
        rx.el.div(
            rx.foreach(
                HomePageState.nav_links,
                lambda link: nav_link(link["name"], link["href"]),
            ),
            rx.el.div(
                rx.el.a(
                    "Experiences",
                    rx.icon("chevron-down", size=16, class_name="ml-1"),
                    class_name="flex items-center text-sm font-medium text-gray-600 hover:text-emerald-700 transition-colors cursor-pointer",
                ),
                rx.el.div(
                    rx.foreach(
                        HomePageState.experiences_dropdown,
                        lambda link: rx.el.a(
                            link["name"],
                            href=link["href"],
                            class_name="block px-4 py-2 text-sm text-gray-700 hover:bg-gray-100",
                        ),
                    ),
                    class_name="absolute z-10 mt-2 w-56 origin-top-right rounded-md bg-white shadow-lg ring-1 ring-black ring-opacity-5 focus:outline-none",
                ),
                class_name="relative group",
            ),
            class_name="hidden lg:flex items-center space-x-8",
        )
    )


def mobile_nav() -> rx.Component:
    return rx.el.div(
        rx.el.button(
            rx.icon("menu", size=24, class_name="text-gray-700"),
            on_click=HomePageState.toggle_mobile_menu,
            class_name="lg:hidden",
        ),
        rx.cond(
            HomePageState.show_mobile_menu,
            rx.el.div(
                rx.el.div(
                    rx.el.div(
                        rx.el.a(
                            "Virunga Expedition Tours",
                            href="/",
                            class_name="text-lg font-bold text-gray-800",
                        ),
                        rx.el.button(
                            rx.icon("x", size=24, class_name="text-gray-700"),
                            on_click=HomePageState.toggle_mobile_menu,
                        ),
                        class_name="flex justify-between items-center p-4 border-b",
                    ),
                    rx.el.nav(
                        rx.foreach(
                            HomePageState.nav_links,
                            lambda link: rx.el.a(
                                link["name"],
                                href=link["href"],
                                class_name="block py-2 px-4 text-base font-medium text-gray-700 hover:bg-gray-50",
                            ),
                        ),
                        rx.el.h3(
                            "Experiences",
                            class_name="px-4 pt-4 pb-2 text-sm font-semibold text-gray-500 uppercase",
                        ),
                        rx.foreach(
                            HomePageState.experiences_dropdown,
                            lambda link: rx.el.a(
                                link["name"],
                                href=link["href"],
                                class_name="block py-2 px-4 text-base font-medium text-gray-700 hover:bg-gray-50",
                            ),
                        ),
                        class_name="py-4",
                    ),
                ),
                class_name="fixed inset-0 z-50 bg-white lg:hidden",
            ),
        ),
    )


def navbar() -> rx.Component:
    return rx.el.header(
        rx.el.div(
            rx.el.div(
                rx.el.a(
                    "Virunga Expedition Tours",
                    href="/",
                    class_name="text-lg font-bold text-gray-800 hover:text-emerald-700 transition-colors",
                ),
                desktop_nav(),
            ),
            rx.el.div(
                rx.el.a(
                    rx.icon("message-circle", size=20, class_name="text-emerald-600"),
                    href="https://wa.me/250788000000",
                    target="_blank",
                    class_name="p-2 hover:bg-gray-100 rounded-full transition-colors",
                ),
                rx.el.a(
                    "Get Quote",
                    href="#",
                    class_name="hidden sm:inline-flex items-center justify-center px-4 py-2 text-sm font-medium text-white bg-emerald-600 rounded-lg shadow-sm hover:bg-emerald-700 transition-colors focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-emerald-500",
                ),
                mobile_nav(),
                class_name="flex items-center space-x-4",
            ),
            class_name="flex items-center justify-between h-16",
        ),
        class_name="sticky top-0 z-40 w-full bg-white/80 backdrop-blur-md border-b border-gray-200 px-4 sm:px-6 lg:px-8",
    )