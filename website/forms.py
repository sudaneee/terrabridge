from django import forms
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Submit, Row, Column, Field
from core.models import ContactMessage, NewsletterSubscriber


class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'phone', 'subject', 'message']
        widgets = {
            'message': forms.Textarea(attrs={'rows': 6}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.layout = Layout(
            Row(
                Column('name', css_class='col-md-6 mb-3'),
                Column('email', css_class='col-md-6 mb-3'),
            ),
            Row(
                Column('phone', css_class='col-md-6 mb-3'),
                Column('subject', css_class='col-md-6 mb-3'),
            ),
            Field('message', css_class='mb-3'),
            Submit('submit', 'Send Message', css_class='btn btn-primary btn-lg px-5'),
        )
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'


class NewsletterForm(forms.Form):
    name = forms.CharField(max_length=200, required=False,
                           widget=forms.TextInput(attrs={'placeholder': 'Your Name (Optional)'}))
    email = forms.EmailField(widget=forms.EmailInput(attrs={'placeholder': 'Your Email Address'}))

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'
