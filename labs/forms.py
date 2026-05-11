from django import forms
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Submit, Row, Column, Field
from .models import LabBooking


class LabBookingForm(forms.ModelForm):
    class Meta:
        model = LabBooking
        fields = ['purpose', 'description', 'start_datetime', 'end_datetime', 'attendees_count', 'equipment']
        widgets = {
            'start_datetime': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'end_datetime': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'description': forms.Textarea(attrs={'rows': 4}),
            'equipment': forms.CheckboxSelectMultiple(),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.layout = Layout(
            Field('purpose', css_class='mb-3'),
            Field('description', css_class='mb-3'),
            Row(
                Column('start_datetime', css_class='col-md-6 mb-3'),
                Column('end_datetime', css_class='col-md-6 mb-3'),
            ),
            Field('attendees_count', css_class='mb-3'),
            Field('equipment', css_class='mb-3'),
            Submit('submit', 'Submit Booking Request', css_class='btn btn-primary px-5'),
        )
        for name, field in self.fields.items():
            if name != 'equipment':
                field.widget.attrs.setdefault('class', 'form-control')
