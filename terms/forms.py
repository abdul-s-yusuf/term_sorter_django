from django import forms
from .models import Term


class TermForm(forms.ModelForm):
    class Meta:
        model = Term
        fields = ["text"]
        widgets = {
            "text": forms.TextInput(attrs={
                "placeholder": "Type a term and press Add",
                "autocomplete": "off",
            })
        }

    def clean_text(self):
        text = (self.cleaned_data.get("text") or "").strip()
        if not text:
            raise forms.ValidationError("Please enter a term.")
        if Term.objects.filter(text__iexact=text).exists():
            raise forms.ValidationError("That term already exists.")
        return text
