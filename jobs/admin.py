from django.contrib import admin
from .models import Job,JobCategory,JobApplication,ContactMessage,Company
# Register your models here.


admin.site.register(JobCategory)
admin.site.register(Job)
admin.site.register(JobApplication)
admin.site.register(ContactMessage)
admin.site.register(Company)
