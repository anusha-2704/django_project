from django.contrib import admin

# Register your models here.
from builder.models import Resume
class Resume_admin(admin.ModelAdmin):
    list_display=['user','name','email','phone','summary','education','skills','projects']
admin.site.register(Resume,Resume_admin)