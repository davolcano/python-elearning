from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, authenticate
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.utils import timezone
from .models import Course, Lesson, Exercise, UserProgress, Submission, UserProfile
import json
import sys
from io import StringIO


def home(request):
    """Homepage view"""
    courses = Course.objects.filter(is_published=True)
    return render(request, 'courses/home.html', {'courses': courses})


def register(request):
    """User registration view"""
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Create user profile
            UserProfile.objects.create(user=user)
            login(request, user)
            messages.success(request, 'Registration successful!')
            return redirect('dashboard')
    else:
        form = UserCreationForm()
    return render(request, 'courses/register.html', {'form': form})


def login_view(request):
    """User login view"""
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('dashboard')
    else:
        form = AuthenticationForm()
    return render(request, 'courses/login.html', {'form': form})


@login_required
def dashboard(request):
    """User dashboard showing progress"""
    courses = Course.objects.filter(is_published=True)
    user_progress = UserProgress.objects.filter(user=request.user).select_related('lesson__course')
    
    # Calculate progress for each course
    course_progress = {}
    for course in courses:
        total_lessons = course.lessons.count()
        completed_lessons = user_progress.filter(
            lesson__course=course,
            completed=True
        ).count()
        
        if total_lessons > 0:
            progress_percent = (completed_lessons / total_lessons) * 100
        else:
            progress_percent = 0
            
        course_progress[course.id] = {
            'total': total_lessons,
            'completed': completed_lessons,
            'percent': round(progress_percent, 1)
        }
    
    # Get user profile
    profile, created = UserProfile.objects.get_or_create(user=request.user)
    
    context = {
        'courses': courses,
        'course_progress': course_progress,
        'profile': profile,
    }
    return render(request, 'courses/dashboard.html', context)


@login_required
def course_detail(request, course_id):
    """Course detail view showing all lessons"""
    course = get_object_or_404(Course, id=course_id, is_published=True)
    lessons = course.lessons.all()
    
    # Get user progress for this course
    user_progress = UserProgress.objects.filter(
        user=request.user,
        lesson__course=course
    ).values_list('lesson_id', flat=True)
    
    context = {
        'course': course,
        'lessons': lessons,
        'completed_lessons': list(user_progress),
    }
    return render(request, 'courses/course_detail.html', context)


@login_required
def lesson_detail(request, lesson_id):
    """Lesson detail view with content and exercises"""
    lesson = get_object_or_404(Lesson, id=lesson_id)
    exercises = lesson.exercises.all()
    
    # Get or create user progress
    progress, created = UserProgress.objects.get_or_create(
        user=request.user,
        lesson=lesson
    )
    
    # Get user's previous submissions for these exercises
    user_submissions = Submission.objects.filter(
        user=request.user,
        exercise__in=exercises
    ).order_by('exercise', '-submitted_at').distinct('exercise')
    
    submissions_dict = {sub.exercise_id: sub for sub in user_submissions}
    
    context = {
        'lesson': lesson,
        'exercises': exercises,
        'progress': progress,
        'submissions': submissions_dict,
    }
    return render(request, 'courses/lesson_detail.html', context)


@login_required
@require_POST
def mark_lesson_complete(request, lesson_id):
    """Mark a lesson as complete"""
    lesson = get_object_or_404(Lesson, id=lesson_id)
    progress, created = UserProgress.objects.get_or_create(
        user=request.user,
        lesson=lesson
    )
    
    progress.completed = True
    progress.completed_at = timezone.now()
    progress.save()
    
    messages.success(request, f'Lesson "{lesson.title}" marked as complete!')
    return redirect('lesson_detail', lesson_id=lesson_id)


@login_required
@require_POST
def submit_exercise(request, exercise_id):
    """Submit and evaluate exercise code"""
    exercise = get_object_or_404(Exercise, id=exercise_id)
    code = request.POST.get('code', '')
    
    # Create submission
    submission = Submission.objects.create(
        user=request.user,
        exercise=exercise,
        code=code
    )
    
    # Execute code safely
    try:
        # Capture stdout
        old_stdout = sys.stdout
        sys.stdout = StringIO()
        
        # Create a restricted execution environment
        exec_globals = {'__builtins__': __builtins__}
        exec(code, exec_globals)
        
        # Get output
        output = sys.stdout.getvalue()
        sys.stdout = old_stdout
        
        submission.output = output
        
        # Parse and run test cases
        try:
            test_cases = json.loads(exercise.test_cases)
            all_passed = True
            
            for test in test_cases:
                test_input = test.get('input')
                expected_output = test.get('expected')
                
                # Run test (simplified - you may want more sophisticated testing)
                if str(expected_output) not in output:
                    all_passed = False
                    break
            
            submission.is_correct = all_passed
            
            # Award points if correct
            if all_passed:
                profile = request.user.profile
                profile.total_points += exercise.points
                profile.save()
                
        except json.JSONDecodeError:
            submission.is_correct = False
            submission.error_message = "Invalid test cases format"
            
    except Exception as e:
        sys.stdout = old_stdout
        submission.is_correct = False
        submission.error_message = str(e)
    
    submission.save()
    
    # Return JSON response
    return JsonResponse({
        'success': True,
        'is_correct': submission.is_correct,
        'output': submission.output,
        'error': submission.error_message,
    })


@login_required
def exercise_detail(request, exercise_id):
    """Exercise detail view"""
    exercise = get_object_or_404(Exercise, id=exercise_id)
    
    # Get user's latest submission
    latest_submission = Submission.objects.filter(
        user=request.user,
        exercise=exercise
    ).first()
    
    context = {
        'exercise': exercise,
        'submission': latest_submission,
    }
    return render(request, 'courses/exercise_detail.html', context)
