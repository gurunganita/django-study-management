from django.shortcuts import render, redirect
from .models import Subject

def home(request):
    student_name = "John"
    context = {
        'name': student_name
    }
    return render(request, 'accounts/home.html', context)

from django.shortcuts import render, redirect, get_object_or_404
from .models import Subject


def subject_list(request):

    if request.method == 'POST':
        name = request.POST.get('name')
        description = request.POST.get('description')

        Subject.objects.create(
            name=name,
            description=description
        )

        return redirect('subject_list')

    subjects = Subject.objects.all()

    context = {
        'subjects': subjects
    }

    return render(request, 'accounts/subjects.html', context)

def edit_subject(request, subject_id):

    subject = get_object_or_404(Subject, id=subject_id)

    if request.method == 'POST':
        subject.name = request.POST.get('name')
        subject.description = request.POST.get('description')

        subject.save()

        return redirect('subject_list')

    return render(request, 'accounts/edit_subject.html', {
        'subject': subject
    })

def delete_subject(request, subject_id):

    subject = get_object_or_404(Subject, id=subject_id)

    if request.method == 'POST':
        subject.delete()
        return redirect('subject_list')

    return redirect('subject_list')