from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class JobCategory(models.Model):

    category_name = models.CharField(max_length=100)

    category_description = models.TextField()

    def __str__(self):
        return self.category_name
class Job(models.Model):

    job_title = models.CharField(max_length=100)

    company_name = models.CharField(max_length=100)

    category = models.ForeignKey(
        JobCategory,
        on_delete=models.CASCADE
    )

    location = models.CharField(max_length=100)

    salary = models.CharField(max_length=50)

    job_type = models.CharField(max_length=50)

    experience = models.CharField(max_length=50)

    description = models.TextField()

    posted_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.job_title


class JobApplication(models.Model):

    job = models.ForeignKey(
        Job,
        on_delete=models.CASCADE
    )
    candidate = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )
    candidate_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    resume = models.FileField(
        upload_to='resumes/',
        blank=True,
        null=True
    )
    applied_date = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.candidate_name

class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.name

class Company(models.Model):

    company_name = models.CharField(max_length=100)
    company_logo = models.ImageField(
        upload_to='company_logos/',
        blank=True,
        null=True
    )
    location = models.CharField(max_length=100)
    industry = models.CharField(max_length=100)
    description = models.TextField()
    website = models.URLField(blank=True, null=True)
    def __str__(self):
        return self.company_name