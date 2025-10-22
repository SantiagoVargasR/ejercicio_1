from django import forms

class InfoStudent (forms.Form):
    name = forms.CharField(max_length=100, label='Student Name')
    age = forms.IntegerField(label='Age')
    grade = forms.CharField(max_length=100, label='Grade')
    subject = forms.CharField(max_length=100, label='Subject')

class InfoTeacher (forms.Form):
    name_teacher = forms.CharField(max_length=100, label='Teacher Name')
    subject = forms.CharField(max_length=100, label='Subject')
