from django import forms
from .models import Student, Company

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = '__all__'


class CompanyForm(forms.ModelForm):
    class Meta:
        model = Company
        fields = '__all__'
