from django.urls import  path
from .views import all_courses,detail_course,create_like
urlpatterns = [
    path('',all_courses,name='all_courses'),
    path('course/<int:course_id>/',detail_course,name='detail'),
    path('add/bookmark/<int:course_id>/',create_like,name='create_like')
]