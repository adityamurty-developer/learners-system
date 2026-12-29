from django.db import models

# Create your models here.
class Course(models.Model):
    course_name = models.CharField(max_length=50)
    course_mentor = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.course_name} - {self.course_mentor}"

class Learner(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    enrollment_no = models.CharField(max_length=8, unique=True)
    attendance = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)

    course = models.ForeignKey(Course, on_delete=models.PROTECT)

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"

    def __str__(self):
        return self.full_name