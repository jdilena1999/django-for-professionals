from django import forms
from django.core.validators import RegexValidator
from django.core.validators import FileExtensionValidator

phone_validator = RegexValidator(
    regex=r"^\+?[0-9\s\-().]{7,20}$",
    message="Enter a valid phone number.",
)
class ContactForm(forms.Form):
    #name = forms.CharField(max_length=100)
    #email = forms.EmailField()
    #message = forms.CharField(widget=forms.Textarea)
    name = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={"class": "form-control"}),
    )
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={"class": "form-control"}),
    )
    phone = forms.CharField(
        required=False,
        validators=[phone_validator],
        widget=forms.TextInput(attrs={"class": "form-control", "type": "tel"}),
    )
    message = forms.CharField(
        widget=forms.Textarea(attrs={"class": "form-control", "rows": 5}),
    )
    file = forms.FileField(
        validators=[FileExtensionValidator(allowed_extensions=["xlsx", "csv"])],
        widget=forms.ClearableFileInput(attrs={"class": "form-control"}),
    )
    