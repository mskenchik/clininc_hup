from django.contrib import admin
from .models import Doctor, ReviewDoctor, ScheduleDoctor, Specialization


@admin.register(Specialization)
class SpecializationAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'is_active')
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('id', 'first_name', 'last_name', 'specialization', 'is_active', 'rating')
    list_filter = ('is_active', 'specialization')


@admin.register(ScheduleDoctor)
class ScheduleDoctorAdmin(admin.ModelAdmin):
    list_display = ('id', 'doctor', 'weekday', 'is_working')


@admin.register(ReviewDoctor)
class ReviewDoctorAdmin(admin.ModelAdmin):
    list_display = ('id', 'doctor', 'user', 'rating', 'moderation_status')
    list_filter = ('moderation_status',)
