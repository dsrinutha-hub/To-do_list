from django.shortcuts import render , redirect

from testapp.models import Tasks


# Create your views here.
def index(request):
    tasks = Tasks.objects.all()

    if request.method == 'POST':
        title = request.POST['title']
        Tasks.objects.create(title=title)
        return redirect('/')
    return render(request, 'testapp/index.html',{'tasks':tasks})

def delete_view(request,id):
    task = Tasks.objects.get(id=id)
    task.delete()
    return redirect('/')
def complete_view(request,id):
    task = Tasks.objects.get(id=id)
    task.completed = True
    task.save()
    return redirect('/')