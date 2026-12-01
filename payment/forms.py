from django import forms
from .models import ShippingAddress

from django import forms
from .models import ShippingAddress  # Replace with the correct model import if needed

# class ShippingForm(forms.ModelForm):
#     recipient_name = forms.CharField(
#         label="",
#         widget=forms.TextInput(attrs={
#             'class': 'form-control',
#         }),
#         required=True,
#         error_messages={'required': 'Recipient Full Name is required.'}
#     )
#     contact_phone = forms.CharField(
#         label="",
#         widget=forms.TextInput(attrs={
#             'class': 'form-control',
#             'pattern': r'^98[4-9]\d{7}$',
#             'title': 'Enter a valid Nepali phone number starting with 98 followed by 8 digits.',
#         }),
#         required=True,
#         error_messages={'required': 'Recipient Contact Number is required.'}
#     )
#     delivery_address = forms.CharField(
#         label="",
#         widget=forms.Textarea(attrs={
#             'class': 'form-control',
#             'rows': 3,
#         }),
#         required=True,
#         error_messages={'required': 'Complete Delivery Address is required.'}
#     )
#     city = forms.CharField(
#         label="",
#         widget=forms.TextInput(attrs={
#             'class': 'form-control',
#         }),
#         required=True,
#         error_messages={'required': 'City/Municipality is required.'}
#     )
#     province = forms.ChoiceField(
#         label="",
#         widget=forms.Select(attrs={
#             'class': 'form-control',
#         }),
#         choices=[
#             ('', 'Select Province'),
#             ('Koshi Province', 'Koshi Province'),
#             ('Madhesh Province', 'Madhesh Province'),
#             ('Bagmati Province', 'Bagmati Province'),
#             ('Gandaki Province', 'Gandaki Province'),
#             ('Lumbini Province', 'Lumbini Province'),
#             ('Karnali Province', 'Karnali Province'),
#             ('Sudurpashchim Province', 'Sudurpashchim Province'),
#         ],
#         required=True,
#         error_messages={'required': 'Please select a province.'}
#     )
#     instructions = forms.CharField(
#         label="",
#         widget=forms.Textarea(attrs={
#             'class': 'form-control',
#             'rows': 2,
#         }),
#         required=False
#     )

#     class Meta:
#         model = ShippingAddress  # Ensure this is the correct model
#         fields = [
#             'recipient_name',
#             'contact_phone',
#             'delivery_address',
#             'city',
#             'province',
#             'instructions',
#         ]

class ShippingForm(forms.ModelForm):
    recipient_name = forms.CharField(
        label="", 
        widget=forms.TextInput(attrs={
            'class': 'form-control', 
            'placeholder': 'Recipient Full Name'
        }), 
        required=True
    )
    contact_phone = forms.CharField(
    label="", 
    widget=forms.TextInput(attrs={
        'class': 'form-control', 
        'placeholder': 'Recipient Contact Number',
        'pattern': r'^98[4-9]\d{7}$',
        'title': 'Enter a valid Nepali phone number starting with 98 followed by 8 digits.'
    }), 
    required=True
)

    delivery_address = forms.CharField(
        label="", 
        widget=forms.Textarea(attrs={
            'class': 'form-control', 
            'placeholder': 'Complete Delivery Address (Include Ward No. or Tole)',
            'rows': 3
        }), 
        required=True
    )
    city = forms.CharField(
        label="", 
        widget=forms.TextInput(attrs={
            'class': 'form-control', 
            'placeholder': 'City/Municipality'
        }), 
        required=True
    )
    province = forms.ChoiceField(
        label="", 
        widget=forms.Select(attrs={
            'class': 'form-control'
        }), 
        choices=[
            ('', 'Select Province'),
            ('Koshi Province', 'Koshi Province'),
            ('Madhesh Province', 'Madhesh Province'),
            ('Bagmati Province', 'Bagmati Province'),
            ('Gandaki Province', 'Gandaki Province'),
            ('Lumbini Province', 'Lumbini Province'),
            ('Karnali Province', 'Karnali Province'),
            ('Sudurpashchim Province', 'Sudurpashchim Province')
        ], 
        required=True
    )
    instructions = forms.CharField(
        label="", 
        widget=forms.Textarea(attrs={
            'class': 'form-control', 
            'placeholder': 'Special Instructions for Delivery (Optional)',
            'rows': 2
        }), 
        required=False
    )

    class Meta:
        model = ShippingAddress  # Replace with the appropriate model
        fields = [
            'recipient_name', 
            'contact_phone', 
            'delivery_address', 
            'city', 
            'province', 
            'instructions'
        ]

class PaymentForm(forms.Form):
	payment_method = forms.ChoiceField(
        label="Payment Method",
        choices=[
            ('cash_on_delivery', 'Cash on Delivery')
        ],
        widget=forms.Select(attrs={'class': 'form-control'}),
        required=True
    )