from django.contrib import admin
from django.db.models import TextField
from datetime import  datetime
from  django.forms import Textarea
from django.utils.safestring import mark_safe
from .models import Course,Student,Comment




admin.site.site_header = 'FN40'
admin.site.site_title = 'admin'
admin.site.login_template = 'admin/login.html'
admin.site.logout_template  = 'admin/logout.html'


class CommentInline(admin.TabularInline):
    model = Comment
    extra = 0
    readonly_fields = ('user',)

    formfield_overrides = {
        TextField: {
            "widget": Textarea(attrs={
                "rows": 2,
                "cols": 40,
            })
        },
    }

    def save_formset(self, request, form, formset, change):
        instances = formset.save(commit=False)

        for instance in instances:
            if not instance.pk and not instance.user:
                instance.user = request.user

            instance.save()

        formset.save_m2m()


class CourseAdmin(admin.ModelAdmin):
    list_display = ('name','published_year','get_image','get_video','description','created','my_test_function','time')
    list_display_links = ('name',)
    list_filter = ('published_year',)
    list_editable = ('published_year',)
    search_fields = ('name','description','published_year')
    # fields = (
    #
    # ('name','published_year'),
    # ('description','poster','video')
    # )

    fieldsets = [
        (
            'KURS HAQIDA',
            {
                'fields':['name','description'],
                'classes':['collapse'],
                'description':'Asosiy Qism'
            }
        ),
        (

            'Media',
            {
                'fields':['poster','video'],
                'classes':['collapse'],
                'description':'Media qismi'
            }
        ),

        (

            'Taqdim etilgan yili',
            {
                'fields':['published_year']
            }
        )
    ]
    inlines = [
        CommentInline
    ]

    def get_image(self,course):
        if course.poster:
            return mark_safe(f'<img src="{course.poster.url}" width = "50px" >')
        else:
            return '-'

    def get_video(self,course):
        if course.video:
            return mark_safe(f'<video src = "{course.video.url}" width = "50px" >')
        else:
            return '-'

    get_image.short_description = 'Rasm'
    get_video.short_description = 'Video'

    @admin.display(boolean=True,description='Tekin')
    def my_test_function(self,obj):
        if obj.published_year>=2020:
            return False
        return True

    @admin.display(description='Necha yil bolgani')
    def time(self,obj):
        return datetime.now().year - obj.published_year

admin.site.register(Course,CourseAdmin)
admin.site.register(Student)


