from django import forms

CATEGORY_CHOICES = (
    ("option1", "option1"),
    ("option2", "option2"),
)

class ContactForm(forms.Form):
    contactReason = forms.ChoiceField(choices=CATEGORY_CHOICES, label='contactReason', widget=forms.Select(attrs={'class':'form-select'}))
    contactName = forms.CharField(max_length=255, required=True, label='Name', initial='', error_messages={'required': 'Enter your name', 'max_length':'Max length is 255'})
    contactEmail = forms.EmailField(max_length=255, required=True, label='Email', initial='')
    contactMessage = forms.CharField(max_length=2000, required=True, label='Message', initial='', widget=forms.Textarea(attrs={'cols':'30', 'rows':'5'}))