from django.db import models
from django.core.validators import FileExtensionValidator
from django.contrib.auth.models import User


# Create your models here.

class Student(models.Model):
    full_name = models.CharField(max_length=255,verbose_name='F.I.O')
    birth_year = models.PositiveSmallIntegerField(null=True,blank=True,verbose_name='Tugilgan yili')
    photo = models.ImageField(upload_to='students/',null=True,blank=True,verbose_name='Rasmi')

    def __str__(self):
        return self.full_name


    class Meta:
        verbose_name = 'Studentlar'
        verbose_name_plural = 'Studentlar'
        ordering = ['full_name']

class Course(models.Model):
    name = models.CharField(max_length=255,verbose_name='Nomi')
    poster = models.ImageField(upload_to='course/images', null=True, blank=True,verbose_name='Rasmi')
    video = models.FileField(upload_to='course/videos', null=True, blank=True,
                             validators=[FileExtensionValidator(['mp4', 'mov', 'avi'],
                                                                message='Faqat mp4, mov, avi formatlariga ruxsat berilgan')])
    description = models.TextField(null=True, blank=True,verbose_name='Qisqacha malumot')
    created = models.DateTimeField(auto_now_add=True,verbose_name='yaratilgani')
    published_year = models.PositiveSmallIntegerField(null=True, blank=True,verbose_name='yili')
    students = models.ManyToManyField(Student)


    class Meta:
        verbose_name = 'Kurslar'
        verbose_name_plural = 'Kurslar'


    def __str__(self):
        return self.name


class CourseLike(models.Model):
    course = models.ForeignKey(Course,on_delete=models.CASCADE)
    user = models.ForeignKey(User,on_delete=models.CASCADE)


class Comment(models.Model):
    text = models.TextField()
    created = models.DateTimeField(auto_now_add=True)
    course = models.ForeignKey(Course,on_delete=models.CASCADE)
    user = models.ForeignKey(User,on_delete=models.SET_NULL,null=True)

    def __str__(self):
        return self.text




