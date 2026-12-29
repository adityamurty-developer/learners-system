from django.contrib import admin
from .models import Course, Learner

# Register your models here.
class LearnerAdmin(admin.ModelAdmin):
    list_display = ('id', 'full_name', 'email', 'enrollment_no', 'is_active',)
    list_filter = ('course',)
    ordering = ('id',)
    search_fields = ('enrollment_no',)

admin.site.register(Course)
admin.site.register(Learner, LearnerAdmin)