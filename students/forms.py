from django import forms

from .models import Student


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ["name", "email", "age", "department"]
        widgets = {
            "name": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "e.g. Alex Johnson"}
            ),
            "email": forms.EmailInput(
                attrs={"class": "form-control", "placeholder": "name@example.com"}
            ),
            "age": forms.NumberInput(
                attrs={"class": "form-control", "placeholder": "e.g. 20"}
            ),
            "department": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "e.g. Computer Science"}
            ),
        }
