import reflex as rx
from app.states.product_page_state import ProductPageState
from app.states.inquiry_form_state import InquiryFormState
from app.components.navigation import navbar
from app.components.footer import footer
from app.components.whatsapp_button import whatsapp_button
from app.components.inquiry_form import inquiry_form


def breadcrumbs() -> rx.Component:
    return rx.el.nav(
        rx.el.ol(
            rx.el.li(rx.el.a("Home", href="/", class_name="hover:text-emerald-700")),
            rx.el.li(
                rx.icon("chevron-right", size=16, class_name="mx-2"),
                rx.el.span(ProductPageState.product_name),
                class_name="flex items-center",
            ),
            class_name="flex items-center text-sm text-gray-600",
        ),
        class_name="mb-4",
    )


def pricing_toggle() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.p("Permit Price", class_name="text-sm text-gray-600"),
            rx.el.h3(ProductPageState.current_price, class_name="text-3xl font-bold"),
        ),
        rx.el.div(
            rx.el.button(
                "International",
                on_click=ProductPageState.set_pricing_mode("international"),
                class_name=rx.cond(
                    ProductPageState.pricing_mode == "international",
                    "px-3 py-1 text-sm bg-emerald-600 text-white rounded-md",
                    "px-3 py-1 text-sm bg-gray-200 rounded-md",
                ),
            ),
            rx.el.button(
                "Resident",
                on_click=ProductPageState.set_pricing_mode("resident"),
                class_name=rx.cond(
                    ProductPageState.pricing_mode == "resident",
                    "px-3 py-1 text-sm bg-emerald-600 text-white rounded-md",
                    "px-3 py-1 text-sm bg-gray-200 rounded-md",
                ),
            ),
            class_name="flex gap-2",
        ),
        class_name="flex justify-between items-center p-4 border rounded-lg",
    )


def package_tabs() -> rx.Component:
    def tab_button(package: rx.Var[dict]) -> rx.Component:
        is_active = ProductPageState.active_package_tab == package["name"]
        return rx.el.button(
            package["name"],
            on_click=ProductPageState.set_active_package_tab(package["name"]),
            class_name=rx.cond(
                is_active,
                "px-4 py-2 text-sm font-semibold text-white bg-emerald-600 rounded-t-lg",
                "px-4 py-2 text-sm font-medium text-gray-600 border-b-2 border-transparent hover:border-gray-300",
            ),
        )

    return rx.el.div(
        rx.el.div(
            rx.foreach(ProductPageState.product.get("packages", []), tab_button),
            class_name="flex border-b",
        ),
        rx.foreach(
            ProductPageState.product.get("packages", []),
            lambda package: rx.cond(
                ProductPageState.active_package_tab == package["name"],
                rx.el.div(
                    rx.el.p(package["description"]),
                    class_name="p-4 border border-t-0 rounded-b-lg",
                ),
                None,
            ),
        ),
        class_name="w-full mt-4",
    )


def faq_section() -> rx.Component:
    def faq_item(faq: rx.Var[dict], index: rx.Var[int]) -> rx.Component:
        is_active = ProductPageState.active_faq == index
        return rx.el.div(
            rx.el.button(
                rx.el.span(faq["question"], class_name="text-left font-medium"),
                rx.icon(
                    "chevron-down", class_name=rx.cond(is_active, "rotate-180", "")
                ),
                on_click=ProductPageState.toggle_faq(index),
                class_name="flex justify-between w-full p-4",
            ),
            rx.cond(is_active, rx.el.div(faq["answer"], class_name="px-4 pb-4"), None),
            class_name="border rounded-lg",
        )

    return rx.el.div(
        rx.el.h2(
            "Frequently Asked Questions", class_name="text-2xl font-bold mt-8 mb-4"
        ),
        rx.el.div(
            rx.foreach(
                ProductPageState.product.get("faqs", []),
                lambda item, index: faq_item(item, index),
            ),
            class_name="space-y-2",
        ),
    )


def info_cards_section() -> rx.Component:
    def info_card(card: rx.Var[dict]) -> rx.Component:
        return rx.el.div(
            rx.icon(card["icon"], class_name="w-6 h-6 text-emerald-600"),
            rx.el.p(card["label"], class_name="text-sm text-gray-500 mt-1"),
            rx.el.p(card["value"], class_name="text-base font-semibold text-gray-800"),
            class_name="flex flex-col items-center justify-center p-4 bg-gray-100 rounded-lg text-center",
        )

    return rx.el.div(
        rx.foreach(ProductPageState.product.get("info_cards", []), info_card),
        class_name="grid grid-cols-3 gap-4 mt-8",
    )


def inclusions_exclusions_section() -> rx.Component:
    def list_item(item: rx.Var[str], icon_name: str, icon_class: str) -> rx.Component:
        return rx.el.li(
            rx.icon(icon_name, class_name=f"w-5 h-5 mr-3 flex-shrink-0 {icon_class}"),
            rx.el.span(item),
            class_name="flex items-center text-gray-700",
        )

    return rx.el.div(
        rx.el.div(
            rx.el.h3(
                "What's Included", class_name="text-xl font-semibold text-gray-800 mb-4"
            ),
            rx.el.ul(
                rx.foreach(
                    ProductPageState.product.get("inclusions", []),
                    lambda item: list_item(item, "square_check", "text-green-500"),
                ),
                class_name="space-y-3",
            ),
        ),
        rx.el.div(
            rx.el.h3(
                "What's Not Included",
                class_name="text-xl font-semibold text-gray-800 mb-4",
            ),
            rx.el.ul(
                rx.foreach(
                    ProductPageState.product.get("exclusions", []),
                    lambda item: list_item(item, "circle_x", "text-red-500"),
                ),
                class_name="space-y-3",
            ),
        ),
        class_name="grid md:grid-cols-2 gap-8 mt-8 p-6 bg-gray-50 rounded-lg",
    )


def product_page() -> rx.Component:
    return rx.el.div(
        navbar(),
        whatsapp_button(),
        rx.el.main(
            rx.el.div(
                breadcrumbs(),
                rx.el.div(
                    rx.el.div(
                        rx.el.h1(
                            ProductPageState.product_name,
                            class_name="text-4xl font-bold text-gray-900",
                        ),
                        rx.el.p(
                            ProductPageState.product.get("tagline", ""),
                            class_name="text-lg text-gray-600 mt-2",
                        ),
                        pricing_toggle(),
                        info_cards_section(),
                        package_tabs(),
                        inclusions_exclusions_section(),
                        faq_section(),
                        class_name="w-full lg:w-2/3 space-y-8",
                    ),
                    rx.el.div(
                        rx.el.div(
                            inquiry_form(
                                prefill_experience=ProductPageState.product_name
                            ),
                            class_name="p-6 bg-gray-50 rounded-lg shadow-sm border border-gray-200",
                        ),
                        id="inquiry-form",
                        class_name="w-full lg:w-1/3 lg:sticky top-24 h-fit",
                    ),
                    class_name="flex flex-col lg:flex-row gap-12 mt-8",
                ),
                class_name="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12",
            )
        ),
        footer(),
        class_name="bg-white font-['Inter']",
    )