from django.contrib import admin
from .models import Course, Lesson, Exercise, UserProgress, Submission, UserProfile


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ['title', 'difficulty', 'order', 'is_published', 'created_at']
    list_filter = ['difficulty', 'is_published']
    search_fields = ['title', 'description']
    list_editable = ['order', 'is_published']


@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ['title', 'course', 'order', 'created_at']
    list_filter = ['course']
    search_fields = ['title', 'content']
    list_editable = ['order']


@admin.register(Exercise)
class ExerciseAdmin(admin.ModelAdmin):
    list_display = ['title', 'lesson', 'order', 'points']
    list_filter = ['lesson__course']
    search_fields = ['title', 'description']
    list_editable = ['order', 'points']


@admin.register(UserProgress)
class UserProgressAdmin(admin.ModelAdmin):
    list_display = ['user', 'lesson', 'completed', 'completed_at']
    list_filter = ['completed', 'lesson__course']
    search_fields = ['user__username', 'lesson__title']
    date_hierarchy = 'completed_at'


@admin.register(Submission)
class SubmissionAdmin(admin.ModelAdmin):
    list_display = ['user', 'exercise', 'is_correct', 'submitted_at']
    list_filter = ['is_correct', 'exercise__lesson__course']
    search_fields = ['user__username', 'exercise__title']
    date_hierarchy = 'submitted_at'
    readonly_fields = ['submitted_at']


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'total_points', 'created_at']
    search_fields = ['user__username', 'bio']
    readonly_fields = ['created_at']
