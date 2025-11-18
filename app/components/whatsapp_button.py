import reflex as rx


def whatsapp_button() -> rx.Component:
    return rx.el.a(
        rx.icon("message-circle", size=28, class_name="text-white"),
        href="https://wa.me/250788000000",
        target="_blank",
        title="Chat with us on WhatsApp",
        class_name="fixed bottom-6 right-6 z-50 flex items-center justify-center w-14 h-14 bg-emerald-600 rounded-full shadow-lg hover:bg-emerald-700 transition-transform hover:scale-110 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-emerald-500 animate-pulse",
    )