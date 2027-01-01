from django.shortcuts import render

def home(request):
    return render(request, 'tasks/home.html')
def dashboard(request):
    return render(request, 'tasks/dashboard.html')
def base(request):
    return render(request, 'tasks/base.html')
def profile(request):
    return render(request, 'tasks/profile.html')
def dashboard(request):
    tasks=[
        {
            'title':'Complete Django Project',
            'status':'In Progress',
        },
        {
                    'title':'Learn Python',
                    'status':'Complete',
        },
        {
                    'title':'Practice SQL',
                    'status':'Pending',
                },
        {
                            'title':'Practice SQL',
                            'status':'Pending',
                        }
    ]
    
    total_tasks = len(tasks)
    completed_task =0
    pending_task =0
    for task in tasks:
        if task['status']=='Completed':
            completed_task +=1
        elif task['status']=='Pending':
            pending_task +=1
            
    context={
            'tasks':tasks,
            'total_tasks':total_tasks,
            'completed_task':completed_task,
            'pending_task':pending_task
        }
    
    return render(request, 'tasks/dashboard.html',context)
