from django import forms
from . models import *


class LoginForm(forms.ModelForm):
  
    class Meta:
        model = Login
        fields = ['email', 'password']
       
class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['name', 'contact']

class Stafform(forms.ModelForm):
    class Meta:
        model = Staff 
        fields = ['staffid', 'staffname','designation', 'gender', 'state', 'district', 'city', 'phoneno'] 

class StationregistrationForm(forms.ModelForm):
    class Meta:
        model = Stationregistration
        fields = ['addressline1', 'addressline2', 'district', 'city', 'state', 'pincode']
        labels = {
            'addressline1': 'Address Line 1',
            'addressline2': 'Address Line 2',
        }
        widgets = {
            'addressline1': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter address line 1'}),
            'pincode': forms.NumberInput(attrs={'class': 'form-control'}),
        }   

class CustomLoginForm(forms.Form):
    email = forms.EmailField()
    password = forms.CharField(widget=forms.PasswordInput)

class CaseregistrationForm(forms.ModelForm):
    class Meta:
        model = Caseregistration
        fields = ['case','description', 'occurence_date', 'occurrence_time']
        widgets = {
            'occurence_date': forms.DateInput(attrs={'type': 'date'}),
            'occurrence_time': forms.TimeInput(attrs={'type': 'time'}),  
        }




class firForm(forms.ModelForm):
    class Meta:
        model = fir
        fields = [
            'year','fir_no','act','sections','section',
            'day','date','time',
            'info_received','gd_entry','info_type',
            'distance','beat_no','address','ps_name','district',
            'complainant_name','guardian_name','dob','nationality',
            'passport','passport_issue','passport_place','occupation',
            'complaint_address','accused_details','delay_reason','stolen_property'
        ]

        widgets = {
            'date': forms.DateInput(attrs={'type':'date'}),
            'time': forms.TimeInput(attrs={'type':'time'}),
            'dob': forms.DateInput(attrs={'type':'date'}),
            
        }

class casestatusForm(forms.ModelForm):
    class Meta:
        model = Case_status
        fields = ['status']
    
class CriminallistForm(forms.ModelForm):
    class Meta:
        model = Criminallist
        fields = ['Photo', 'Criminal_Name', 'Criminal_History']

DESIGNATION_CHOICES = [
        ('Constable', 'Constable'),
        ('Head Constable', 'Head Constable'),
        ('ASI', 'Assistant Sub Inspector'),
        ('SI', 'Sub Inspector'),
        ('Inspector', 'Inspector'),
        ('DSP', 'Deputy Superintendent of Police'),
        ('SP', 'Superintendent of Police'),
    ]


class SalaryForm(forms.ModelForm):
    designation = forms.ChoiceField(choices=DESIGNATION_CHOICES)
    class Meta:
        model = Salary
        fields = ['designation', 'basic_salary', 'hra', 'da', 'pf']

class ChatForm(forms.ModelForm):
    chat = forms.CharField(
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'rows': 4,
            'placeholder': 'Type your message here...'
        }),
        label="Message"
    )
    class Meta:
        model = Chat
        fields = ['chat']
class ReplyForm(forms.ModelForm):
    reply = forms.CharField(
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'rows': 4,
            'placeholder': 'Type your reply here...'
        }),
        label="Reply"
    )
    class Meta:
        model = Chat
        fields = ['reply']
