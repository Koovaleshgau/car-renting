from django import forms
from .models import Booking, Customer, Payment, Review

class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['customer', 'car', 'start_date', 'end_date']
        widgets = {
            'start_date': forms.DateInput(attrs={'type': 'date'}),
            'end_date': forms.DateInput(attrs={'type': 'date'}),
        }


class CustomerForm(forms.ModelForm):
    password_confirm = forms.CharField(widget=forms.PasswordInput(), label="Confirm Password")

    class Meta:
        model = Customer
        fields = ['full_name', 'email', 'phone', 'password']
        widgets = {
            'password': forms.PasswordInput(),
        }

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        password_confirm = cleaned_data.get("password_confirm")

        if password != password_confirm:
            raise forms.ValidationError("Passwords do not match")
        return cleaned_data


class PaymentForm(forms.ModelForm):
    class Meta:
        model = Payment
        fields = ['booking', 'amount']
        widgets = {
            'booking': forms.HiddenInput(),
            'amount': forms.NumberInput(attrs={'readonly': 'readonly'}),
        }


class ReviewForm(forms.ModelForm):
    RATING_CHOICES = [(i, str(i)) for i in range(1, 11)]
    rating = forms.ChoiceField(choices=RATING_CHOICES, widget=forms.Select)

    class Meta:
        model = Review
        fields = ['customer', 'car', 'rating', 'comment']
        widgets = {
            'customer': forms.HiddenInput(),
            'car': forms.HiddenInput(),
        }