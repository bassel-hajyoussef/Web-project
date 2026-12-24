from django.core.validators import RegexValidator
from django.db import models

# Create your models here.
student_code_validator = RegexValidator(
    regex=r"^(?:[A-Za-z]{3})?\d{7}$",
    message="أدخل رقمك الجامعي (مثال ENG2425041)",
)
phone_number_validator = RegexValidator(
    regex=r"^\+?1?\d{9,15}$",
    message="يجب أن يُدخل رقم الهاتف بالصيغة '+963999999'. يُسمح بـ 15 خانة كحد أقصى."
)

class Student(models.Model):

    class Department(models.TextChoices):
        ENGINEERING = 'ENG', 'الهندسة'
        ECONOMICS = 'ECO', 'الاقتصاد'

    class AcademicYear(models.IntegerChoices):
        FIRST = 1, "السنة الأولى"
        SECOND = 2, "السنة الثانية"
        THIRD = 3, "السنة الثالثة"
        FOURTH = 4, "السنة الرابعة"

    class RoomType(models.TextChoices):
        SINGLE = "SINGLE", 'مفردة'
        DOUBLE = "DOUBLE", 'مزدوجة'

    full_name = models.CharField(max_length=100)
    code = models.CharField(validators=[student_code_validator], max_length=10, unique=True)
    department = models.TextField(max_length=30, choices=Department.choices)
    academic_year = models.PositiveSmallIntegerField(choices=AcademicYear.choices)
    phone_number = models.TextField(validators=[phone_number_validator], max_length=16)
    email = models.EmailField(unique=True)
    room_type = models.CharField(max_length=6, default=RoomType.DOUBLE ,choices=RoomType.choices)