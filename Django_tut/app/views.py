from django.shortcuts import render

people = []


def welcome(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        age = request.POST.get('age')
        if name and age:
            people.append({'name': name, 'age': age})
    return render(request, 'app/welcome.html', {'people': people})
