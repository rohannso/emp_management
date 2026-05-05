from django.db import models

class Employee(models.Model):

    DEPARTMENT_CHOICES = [
        ('Python', 'Python'),
        ('Java', 'Java'),
        ('DBMS', 'DBMS'),
        ('Web Development', 'Web Development'),
        ('Data Science', 'Data Science'),
        ('DevOps', 'DevOps'),
    ]

    emp_id         = models.AutoField(primary_key=True)
    emp_name       = models.CharField(max_length=100)
    emp_email      = models.EmailField(unique=True)
    emp_mob        = models.CharField(max_length=15)
    emp_loc        = models.CharField(max_length=100)
    emp_department = models.CharField(max_length=50,choices=DEPARTMENT_CHOICES)

    def __str__(self):
        return f"{self.emp_name} ({self.emp_department})"