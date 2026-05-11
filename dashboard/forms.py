from django import forms
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Submit, Row, Column, Field
from fellowship.models import Application


class ReviewForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = ['status', 'academic_score', 'innovation_score', 'leadership_score',
                  'overall_score', 'reviewer_notes', 'rejection_reason']
        widgets = {
            'reviewer_notes': forms.Textarea(attrs={'rows': 4}),
            'rejection_reason': forms.Textarea(attrs={'rows': 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.layout = Layout(
            Field('status', css_class='mb-3'),
            Row(
                Column('academic_score', css_class='col-md-3 mb-3'),
                Column('innovation_score', css_class='col-md-3 mb-3'),
                Column('leadership_score', css_class='col-md-3 mb-3'),
                Column('overall_score', css_class='col-md-3 mb-3'),
            ),
            Field('reviewer_notes', css_class='mb-3'),
            Field('rejection_reason', css_class='mb-3'),
            Submit('submit', 'Save Review', css_class='btn btn-primary px-5'),
        )
        for field in self.fields.values():
            field.widget.attrs.setdefault('class', 'form-control')
