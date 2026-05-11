from django import forms
from django.contrib.auth import get_user_model
from allauth.account.forms import SignupForm
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Submit, Row, Column, Field

User = get_user_model()


class CustomSignupForm(SignupForm):
    first_name = forms.CharField(max_length=100, label='First Name')
    last_name = forms.CharField(max_length=100, label='Last Name')

    def save(self, request):
        user = super().save(request)
        user.first_name = self.cleaned_data.get('first_name', '')
        user.last_name = self.cleaned_data.get('last_name', '')
        user.save()
        return user


class UserProfileForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'username', 'bio', 'avatar',
                  'phone', 'country', 'city', 'linkedin_url', 'twitter_url',
                  'github_url', 'website_url']
        widgets = {
            'bio': forms.Textarea(attrs={'rows': 4}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.layout = Layout(
            Row(
                Column('first_name', css_class='col-md-6 mb-3'),
                Column('last_name', css_class='col-md-6 mb-3'),
            ),
            Row(
                Column('username', css_class='col-md-6 mb-3'),
                Column('phone', css_class='col-md-6 mb-3'),
            ),
            Row(
                Column('country', css_class='col-md-6 mb-3'),
                Column('city', css_class='col-md-6 mb-3'),
            ),
            Field('bio', css_class='mb-3'),
            Field('avatar', css_class='mb-3'),
            Row(
                Column('linkedin_url', css_class='col-md-6 mb-3'),
                Column('twitter_url', css_class='col-md-6 mb-3'),
            ),
            Row(
                Column('github_url', css_class='col-md-6 mb-3'),
                Column('website_url', css_class='col-md-6 mb-3'),
            ),
            Submit('submit', 'Update Profile', css_class='btn btn-primary px-5'),
        )
        for field in self.fields.values():
            field.widget.attrs.setdefault('class', 'form-control')
