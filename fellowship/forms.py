from django import forms
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Submit, Row, Column, Field, HTML
from .models import Application


class ApplicationStep1Form(forms.ModelForm):
    class Meta:
        model = Application
        fields = ['date_of_birth', 'gender', 'nationality', 'country_of_residence', 'city', 'phone']
        widgets = {
            'date_of_birth': forms.DateInput(attrs={'type': 'date'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.layout = Layout(
            Row(
                Column('date_of_birth', css_class='col-md-6 mb-3'),
                Column('gender', css_class='col-md-6 mb-3'),
            ),
            Row(
                Column('nationality', css_class='col-md-6 mb-3'),
                Column('country_of_residence', css_class='col-md-6 mb-3'),
            ),
            Row(
                Column('city', css_class='col-md-6 mb-3'),
                Column('phone', css_class='col-md-6 mb-3'),
            ),
            Submit('submit', 'Save & Continue', css_class='btn btn-primary px-5'),
        )
        for field in self.fields.values():
            field.widget.attrs.setdefault('class', 'form-control')


class ApplicationStep2Form(forms.ModelForm):
    class Meta:
        model = Application
        fields = ['highest_degree', 'field_of_study', 'institution', 'graduation_year', 'gpa']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.layout = Layout(
            Row(
                Column('highest_degree', css_class='col-md-6 mb-3'),
                Column('field_of_study', css_class='col-md-6 mb-3'),
            ),
            Field('institution', css_class='mb-3'),
            Row(
                Column('graduation_year', css_class='col-md-6 mb-3'),
                Column('gpa', css_class='col-md-6 mb-3'),
            ),
            Submit('submit', 'Save & Continue', css_class='btn btn-primary px-5'),
        )
        for field in self.fields.values():
            field.widget.attrs.setdefault('class', 'form-control')


class ApplicationStep3Form(forms.ModelForm):
    class Meta:
        model = Application
        fields = ['statement_of_purpose', 'research_interest', 'innovation_proposal',
                  'skills', 'experience', 'achievements', 'why_terrabridge']
        widgets = {
            'statement_of_purpose': forms.Textarea(attrs={'rows': 6}),
            'research_interest': forms.Textarea(attrs={'rows': 4}),
            'innovation_proposal': forms.Textarea(attrs={'rows': 5}),
            'skills': forms.Textarea(attrs={'rows': 3}),
            'experience': forms.Textarea(attrs={'rows': 4}),
            'achievements': forms.Textarea(attrs={'rows': 4}),
            'why_terrabridge': forms.Textarea(attrs={'rows': 4}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.layout = Layout(
            Field('statement_of_purpose', css_class='mb-3'),
            Field('research_interest', css_class='mb-3'),
            Field('innovation_proposal', css_class='mb-3'),
            Field('skills', css_class='mb-3'),
            Field('experience', css_class='mb-3'),
            Field('achievements', css_class='mb-3'),
            Field('why_terrabridge', css_class='mb-3'),
            Submit('submit', 'Save & Continue', css_class='btn btn-primary px-5'),
        )
        for field in self.fields.values():
            field.widget.attrs.setdefault('class', 'form-control')


class ApplicationStep4Form(forms.ModelForm):
    class Meta:
        model = Application
        fields = ['cv', 'portfolio', 'transcript', 'photo']
        widgets = {
            'cv': forms.FileInput(attrs={'accept': '.pdf,.doc,.docx'}),
            'portfolio': forms.FileInput(attrs={'accept': '.pdf,.zip'}),
            'transcript': forms.FileInput(attrs={'accept': '.pdf'}),
            'photo': forms.FileInput(attrs={'accept': 'image/*'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.layout = Layout(
            Row(
                Column('cv', css_class='col-md-6 mb-3'),
                Column('transcript', css_class='col-md-6 mb-3'),
            ),
            Row(
                Column('portfolio', css_class='col-md-6 mb-3'),
                Column('photo', css_class='col-md-6 mb-3'),
            ),
            Submit('submit', 'Save & Continue', css_class='btn btn-primary px-5'),
        )
        for field in self.fields.values():
            field.widget.attrs.setdefault('class', 'form-control')
