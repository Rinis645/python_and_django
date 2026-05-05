from django import forms
from .models import Contact

class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ['first_name', 'last_name', 'email', 'phone_number', 'address']

    def clean_email(self):
        email = self.cleaned_data.get('email').lower()
        exists = Contact.objects.filter(email__iexact=email)
        if self.instance.pk:
            exists = exists.exclude(pk=self.instance.pk)
        
        if exists.exists():
            raise forms.ValidationError("A contact with this email already exists.")
        return email

    def clean(self):
        cleaned_data = super().clean()
        first_name = cleaned_data.get('first_name')
        last_name = cleaned_data.get('last_name')

        if first_name and last_name:
            exists = Contact.objects.filter(
                first_name__iexact=first_name,
                last_name__iexact=last_name
            )
            if self.instance.pk:
                exists = exists.exclude(pk=self.instance.pk)
            
            if exists.exists():
                raise forms.ValidationError(
                    "A contact with this exact first and last name already exists."
                )
        return cleaned_data
