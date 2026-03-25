from django import forms


class ContactForm(forms.Form):
    name = forms.CharField(max_length=120, required=True)
    email = forms.EmailField(required=True)
    message = forms.CharField(widget=forms.Textarea, required=True)


class PartnerForm(forms.Form):
    organization_name = forms.CharField(max_length=180, required=True)
    contact_person = forms.CharField(max_length=120, required=True)
    email = forms.EmailField(required=True)
    phone = forms.CharField(max_length=50, required=True)
    message = forms.CharField(widget=forms.Textarea, required=True)
