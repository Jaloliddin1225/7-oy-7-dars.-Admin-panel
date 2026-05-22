from django.shortcuts import render, get_object_or_404, redirect
from .models import Course, CourseLike
from django.contrib.auth.decorators import login_required


# Create your views here.

def all_courses(request):
    courses = Course.objects.all()
    if request.user.is_authenticated:
        for course in courses:
            if CourseLike.objects.filter(course=course, user=request.user).exists():
                course.like = True
            else:
                course.like = False
            course.save()
    context = {
        'courses': courses
    }

    return render(request, 'course/all_courses.html', context)


def detail_course(request, course_id):
    course = Course.objects.get(pk=course_id)
    return render(request, 'course/detail.html', {'course': course})


@login_required(login_url='all_courses')
def create_like(request, course_id):
    course = get_object_or_404(Course, pk=course_id)
    like, created = CourseLike.objects.get_or_create(course=course, user=request.user)
    if not created:
        like.delete()
    return redirect('all_courses')
