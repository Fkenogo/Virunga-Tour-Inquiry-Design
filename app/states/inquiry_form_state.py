import reflex as rx
from typing import TypedDict, Optional, Literal
import re
import asyncio


class InquiryFormData(TypedDict):
    name: str
    email: str
    phone: str
    country: str
    experience: str
    travel_date: str
    is_flexible: bool
    alt_dates: str
    adults: int
    children: int
    accommodation: str
    special_reqs: str
    how_heard: str


class InquiryFormState(rx.State):
    form_data: InquiryFormData = {
        "name": "",
        "email": "",
        "phone": "",
        "country": "",
        "experience": "",
        "travel_date": "",
        "is_flexible": False,
        "alt_dates": "",
        "adults": 1,
        "children": 0,
        "accommodation": "Mid-Range",
        "special_reqs": "",
        "how_heard": "",
    }
    form_errors: dict[str, str] = {}
    is_submitting: bool = False
    form_submitted_successfully: bool = False
    countries: list[str] = [
        "United States",
        "United Kingdom",
        "Germany",
        "Canada",
        "Australia",
        "Other",
    ]
    how_heard_options: list[str] = [
        "Google Search",
        "Social Media",
        "Friend/Family Referral",
        "Travel Blog",
        "Other",
    ]

    def _validate_form(self) -> bool:
        errors = {}
        if not self.form_data["name"].strip():
            errors["name"] = "Name is required."
        if not re.match("[^@]+@[^@]+\\.[^@]+", self.form_data["email"]):
            errors["email"] = "Please enter a valid email address."
        if not self.form_data["travel_date"]:
            errors["travel_date"] = "Please select a preferred travel date."
        if self.form_data["adults"] < 1:
            errors["adults"] = "At least one adult must be traveling."
        self.form_errors = errors
        return not errors

    @rx.event
    def handle_form_change(self, form_data: dict):
        """Update form data and clear errors for the changed field."""
        field = list(form_data.keys())[0]
        self.form_data[field] = list(form_data.values())[0]
        if field in self.form_errors:
            self.form_errors.pop(field, None)

    @rx.event
    def set_is_flexible(self, checked: bool):
        self.form_data["is_flexible"] = checked

    @rx.event
    async def handle_submit(self, form_data: dict):
        """Handle the form submission."""
        self.is_submitting = True
        self.form_data.update(form_data)
        self.form_data["is_flexible"] = bool(form_data.get("is_flexible"))
        self.form_data["adults"] = int(form_data.get("adults", 1))
        self.form_data["children"] = int(form_data.get("children", 0))
        yield
        if not self._validate_form():
            self.is_submitting = False
            yield rx.toast.error("Please correct the errors in the form.")
            return
        await asyncio.sleep(2)
        self.is_submitting = False
        self.form_submitted_successfully = True
        yield rx.redirect("/thank-you")
        yield InquiryFormState.reset_form()

    @rx.event
    def prefill_experience(self, experience: str):
        self.form_data["experience"] = experience

    @rx.event
    def reset_form(self):
        self.form_data = {
            "name": "",
            "email": "",
            "phone": "",
            "country": "",
            "experience": "",
            "travel_date": "",
            "is_flexible": False,
            "alt_dates": "",
            "adults": 1,
            "children": 0,
            "accommodation": "Mid-Range",
            "special_reqs": "",
            "how_heard": "",
        }
        self.form_errors = {}
        self.is_submitting = False
        self.form_submitted_successfully = False