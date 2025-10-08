from django.shortcuts import render

from .models import Student


def students_list(request):
    template = 'school/students_list.html'

    # Получаем всех студентов с их учителями, упорядочиваем по группе
    students = Student.objects.all().prefetch_related('teachers').order_by('group')

    context = {
        'object_list': students
    }

    return render(request, template, context)