from django import forms

DEPARTMENT_CHOICES = [
    ("الهندسة المعلوماتية", "القانون"),
    ("الهندسة المدنية", "جيوبوليتيكا")
]
class StudentForm(forms.Form):
    full_name = forms.CharField(label= 'الاسم الكامل', max_length=100)
    code = forms.CharField(max_length=10),
    department = forms.ChoiceField(choices=DEPARTMENT_CHOICES,
                                   widget=forms.Select(attrs={"class": "form-select"}))
    