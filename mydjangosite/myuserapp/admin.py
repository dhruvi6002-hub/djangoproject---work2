from django.contrib import admin


# Register your models here.

from . models import Student
from .models import Category,Product

admin.site.register(Student)
admin.site.register(Category)
admin.site.register(Product)