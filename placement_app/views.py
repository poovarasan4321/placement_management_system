from django.shortcuts import render, redirect,HttpResponse
from .forms import StudentForm, CompanyForm
from .models import Student


def Home(request):
    return render(request,"home.html")



def add_student(request):
    form = StudentForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('final_status')
    return render(request, 'add_student.html', {'form': form})


def add_company(request):
    form = CompanyForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('final_status')
    return render(request, 'add_company.html', {'form': form})


def final_status(request):
    students = Student.objects.all()
    return render(request, 'final_status.html', {'students': students})



from django.shortcuts import get_object_or_404

def update_student(request, id):
    student = get_object_or_404(Student, id=id)
    form = StudentForm(request.POST or None, instance=student)
    if form.is_valid():
        form.save()
        return redirect('final_status')
    return render(request, 'add_student.html', {'form': form})


def delete_student(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect('final_status')
