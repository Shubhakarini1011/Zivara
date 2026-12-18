
from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import ArtistApplication
from .models import BeauticianOrder




class SignupForm(UserCreationForm):

    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            'placeholder': 'Enter your email'
        })
    )

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']



class LoginForm(forms.Form):

    username = forms.CharField(
        max_length=150,
        widget=forms.TextInput(attrs={
            'placeholder': 'Enter your username'
        })
    )

    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Enter your password'
        })
    )


class ArtistApplicationForm(forms.ModelForm):

    class Meta:
        model = ArtistApplication

        fields = [
            'artist_name',
            'email',
            'phone',
            'address',
            'specialization',
            'experience',
            'preferred_interview_date',
            'preferred_interview_time',
            'resume',
            'certificate',
            'work_sample',
            'aadhaar_card',
        ]

        widgets = {
            'artist_name': forms.TextInput(
                attrs={'placeholder': 'Enter your name'}
            ),

            'email': forms.EmailInput(
                attrs={'placeholder': 'Enter your email'}
            ),

            'phone': forms.TextInput(
                attrs={'placeholder': 'Enter phone number'}
            ),

            'address': forms.Textarea(
                attrs={
                    'placeholder': 'Enter your address',
                    'rows': 3
                }
            ),

            'experience': forms.TextInput(
                attrs={'placeholder': 'Example: 2 Years'}
            ),

            'preferred_interview_date': forms.DateInput(
                attrs={'type': 'date'}
            ),

            'preferred_interview_time': forms.TimeInput(
                attrs={'type': 'time'}
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['preferred_interview_date'].required = True
        self.fields['preferred_interview_time'].required = True
        self.fields['aadhaar_card'].required = True

    def clean_aadhaar_card(self):
        file = self.cleaned_data.get('aadhaar_card')

        if file:
            allowed_types = [
                'application/pdf',
                'image/jpeg',
                'image/png',
            ]

            if file.content_type not in allowed_types:
                raise forms.ValidationError(
                    'Upload Aadhaar as PDF, JPG or PNG only.'
                )

            if file.size > 5 * 1024 * 1024:
                raise forms.ValidationError(
                    'File size must be below 5 MB.'
                )

        return file
class BeauticianBookingForm(forms.ModelForm):

    class Meta:
        model = BeauticianOrder

        fields = [
            'customer_name',
            'phone',
            'beauty_service',
            'booking_date',
            'booking_time',
            'message',
        ]

        widgets = {

            'customer_name': forms.TextInput(attrs={
                'placeholder': 'Enter your name'
            }),

            'phone': forms.TextInput(attrs={
                'placeholder': 'Enter 10 digit phone number'
            }),

            'booking_date': forms.DateInput(attrs={
                'type': 'date'
            }),

            'booking_time': forms.TimeInput(attrs={
                'type': 'time'
            }),

            'message': forms.Textarea(attrs={
                'placeholder': 'Tell us your requirements',
                'rows': 4
            }),

        }

    def clean_phone(self):
        phone = self.cleaned_data.get('phone')

        if not phone.isdigit() or len(phone) != 10:
            raise forms.ValidationError(
                'Enter a valid 10 digit phone number.'
            )

        return phone

    def clean_booking_date(self):
        from django.utils import timezone

        date = self.cleaned_data.get('booking_date')

        if date and date < timezone.localdate():
            raise forms.ValidationError(
                'Please select today or a future date.'
            )

        return date