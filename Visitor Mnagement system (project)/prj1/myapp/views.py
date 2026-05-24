from django.shortcuts import render, redirect
from .models import Visitor


def create_visitor(request):

    if request.method == 'POST':

        name = request.POST.get('name')
        age = request.POST.get('age')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        purpose = request.POST.get('purpose')
        address = request.POST.get('address')

        visitorphoto = request.FILES.get('visitorphoto')

        if age == "":
            age = None
        else:
            age = int(age)

        Visitor.objects.create(

            name=name,
            age=age,
            email=email,
            phone=phone,
            purpose=purpose,
            address=address,
            visitorphoto=visitorphoto

        )

        return redirect('/create/')

    return render(request, 'create_visitor.html')


def visitor_list(request):

    visitors = Visitor.objects.all()

    return render(
        request,
        'visitor_list.html',
        {'visitors': visitors}
    )


def update_visitor(request, id):

    visitor = Visitor.objects.get(id=id)

    if request.method == 'POST':

        visitor.name = request.POST.get('name')
        visitor.age = request.POST.get('age')
        visitor.email = request.POST.get('email')
        visitor.phone = request.POST.get('phone')
        visitor.address = request.POST.get('address')
        visitor.purpose = request.POST.get('purpose')

        if request.FILES.get('visitorphoto'):
            visitor.visitorphoto = request.FILES.get('visitorphoto')

        visitor.save()

        return redirect('visitor_list')

    return render(
        request,
        'update_visitor.html',
        {'visitor': visitor}
    )


def delete_visitor(request, id):

    visitor = Visitor.objects.get(id=id)

    visitor.delete()

    return redirect('visitor_list')