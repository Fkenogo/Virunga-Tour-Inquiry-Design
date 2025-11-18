import reflex as rx
from app.states.inquiry_form_state import InquiryFormState


def form_field(
    label: str,
    placeholder: str,
    field_name: str,
    field_type: str = "text",
    is_required: bool = False,
    error_message: rx.Var[str] = None,
) -> rx.Component:
    return rx.el.div(
        rx.el.label(
            label,
            rx.cond(is_required, rx.el.span(" *", class_name="text-red-500"), None),
            class_name="block text-sm font-medium text-gray-700 mb-1",
        ),
        rx.el.input(
            placeholder=placeholder,
            name=field_name,
            type=field_type,
            default_value=InquiryFormState.form_data[field_name],
            on_change=lambda val: InquiryFormState.handle_form_change(
                {field_name: val}
            ),
            class_name="w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-emerald-500 focus:border-emerald-500 sm:text-sm",
        ),
        rx.cond(
            error_message,
            rx.el.p(error_message, class_name="text-xs text-red-500 mt-1"),
            None,
        ),
        class_name="w-full",
    )


def inquiry_form(prefill_experience: rx.Var[str] | None = None) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon("shield-check", size=20, class_name="text-emerald-500 mr-2"),
            rx.el.p(
                "Response within 24 hours guaranteed",
                class_name="text-sm font-medium text-gray-700",
            ),
            class_name="flex items-center justify-center p-2 bg-emerald-50 rounded-lg border border-emerald-200",
        ),
        rx.el.form(
            rx.el.input(
                type="hidden", name="experience", default_value=prefill_experience
            ),
            form_field(
                "Full Name",
                "John Doe",
                "name",
                is_required=True,
                error_message=InquiryFormState.form_errors.get("name"),
            ),
            form_field(
                "Email Address",
                "you@example.com",
                "email",
                field_type="email",
                is_required=True,
                error_message=InquiryFormState.form_errors.get("email"),
            ),
            form_field(
                "Phone Number (Optional)", "+1 555-123-4567", "phone", field_type="tel"
            ),
            form_field(
                "Preferred Travel Date",
                "",
                "travel_date",
                field_type="date",
                is_required=True,
                error_message=InquiryFormState.form_errors.get("travel_date"),
            ),
            rx.el.label(
                rx.el.input(
                    type="checkbox",
                    name="is_flexible",
                    default_value=InquiryFormState.form_data["is_flexible"].to_string(),
                    class_name="mr-2 h-4 w-4 text-emerald-600 border-gray-300 rounded focus:ring-emerald-500",
                ),
                "I'm flexible with my dates",
                class_name="flex items-center text-sm text-gray-700",
            ),
            rx.cond(
                InquiryFormState.form_data["is_flexible"],
                form_field(
                    "Alternative Dates",
                    "e.g., Late June or any week in July",
                    "alt_dates",
                ),
                None,
            ),
            rx.el.div(
                form_field(
                    "Adults (16+)",
                    "2",
                    "adults",
                    field_type="number",
                    is_required=True,
                    error_message=InquiryFormState.form_errors.get("adults"),
                ),
                form_field("Children (0-15)", "0", "children", field_type="number"),
                class_name="grid grid-cols-2 gap-4",
            ),
            rx.el.button(
                rx.cond(
                    InquiryFormState.is_submitting,
                    rx.el.div(rx.spinner(class_name="mr-2"), "Submitting..."),
                    "Get My Custom Quote",
                ),
                type="submit",
                disabled=InquiryFormState.is_submitting,
                class_name="w-full inline-flex items-center justify-center px-6 py-3 text-base font-medium text-white bg-emerald-600 border border-transparent rounded-md shadow-sm hover:bg-emerald-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-emerald-500 disabled:opacity-50 disabled:cursor-not-allowed",
            ),
            on_submit=InquiryFormState.handle_submit,
            reset_on_submit=True,
            class_name="space-y-4",
        ),
        class_name="space-y-6",
    )