from django import forms
from .models import Recipe, Ingredient, Instruction, PortfolioProfile, Bakery
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class RecipeForm(forms.ModelForm):
    class Meta:
        model = Recipe
        fields = ['title', 'description', 'time_required', 'image']

class CustomUserCreationForm(UserCreationForm):
    first_name = forms.CharField(required=True, max_length=30)
    last_name = forms.CharField(required=True, max_length=30)
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password1', 'password2']

class IngredientForm(forms.ModelForm):
    class Meta:
        model = Ingredient
        fields = ['quantity', 'name']
        widgets = {
            'quantity': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. 500 g', 'aria-label': 'Amount'}),
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. bread flour', 'aria-label': 'Ingredient'}),
        }


class InstructionForm(forms.ModelForm):
    class Meta:
        model = Instruction
        fields = ['step_text']
        widgets = {
            'step_text': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 2,
                'placeholder': 'Describe this step...',
                'aria-label': 'Step instructions',
            }),
        }


class PortfolioProfileForm(forms.ModelForm):
    class Meta:
        model = PortfolioProfile
        fields = [
            'display_name', 'title', 'hometown', 'undergraduate_degree', 'graduate_degree',
            'intro', 'personal', 'education', 'experience',
            'credentials', 'profile_picture', 'education_photo', 'experience_photo',
        ]
        widgets = {
            'intro': forms.Textarea(attrs={'rows': 3}),
            'personal': forms.Textarea(attrs={'rows': 7}),
            'education': forms.Textarea(attrs={'rows': 6}),
            'experience': forms.Textarea(attrs={'rows': 6}),
            'credentials': forms.Textarea(attrs={'rows': 6}),
            'profile_picture': forms.ClearableFileInput(attrs={'accept': 'image/*'}),
            'education_photo': forms.ClearableFileInput(attrs={'accept': 'image/*'}),
            'experience_photo': forms.ClearableFileInput(attrs={'accept': 'image/*'}),
        }


class BakeryForm(forms.ModelForm):
    class Meta:
        model = Bakery
        fields = [
            'name', 'tier', 'address', 'city', 'metropolitan_area', 'state', 'postal_code',
            'country', 'website', 'phone',
        ]
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Bakery name'}),
            'address': forms.TextInput(attrs={'placeholder': 'Street address'}),
            'city': forms.TextInput(attrs={'placeholder': 'City'}),
            'metropolitan_area': forms.TextInput(attrs={'placeholder': 'Closest major city / metro area'}),
            'state': forms.TextInput(attrs={'placeholder': 'State'}),
            'postal_code': forms.TextInput(attrs={'placeholder': 'ZIP / postal code'}),
            'country': forms.TextInput(attrs={'placeholder': 'Country'}),
            'website': forms.URLInput(attrs={'placeholder': 'https://example.com'}),
            'phone': forms.TextInput(attrs={'placeholder': '(555) 555-5555'}),
        }
