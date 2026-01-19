from django.contrib import messages
from django.db.models import Prefetch, F, Q
from django.db.models.aggregates import Count, Sum
from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404

from .forms import TourForm, ClientForm
from .models import Tour, Client, ClientTour


def index(request):
    tours = []
    # if request.method == 'GET':
    #     if request.GET.get('query', '') != '':
    #         tours = Tour.objects.filter(
    #             Q(name__icontains=request.GET.get('query', '')) |
    #             Q(location__icontains=request.GET.get('query', ''))
    #         )
    #     else:
    #         tours = Tour.objects.all()
    #
    #     if request.GET.get('sort', '') != '':
    #         sort = request.GET.get('sort', '').split('-')
    #         field = sort[0]
    #         ag = sort[1]
    #         print(sort)
    #         if ag == "asc":
    #             tours = tours.order_by(field)
    #         else:
    #             tours = tours.order_by("-" + field)
    tours = Tour.objects.filter(price__gt=8000, price__lt=10000)

    return render(request, 'tours/index.html', context={"tours": tours})


def tour_manage(request):
    tours = []
    if request.method == 'GET':
        if request.GET.get('query', '') != '':
            print("Ищем по запросу")
            tours = Tour.objects.filter(
                Q(name__icontains=request.GET.get('query', '')) |
                Q(location__icontains=request.GET.get('query', ''))
            )
        else:
            print("Формируем все данные")
            tours = Tour.objects.all()

    return render(request, "tours/tour_manage.html", context={"tours": tours})


def tour_sign_up(request, tour_id):
    if request.method == 'POST':
        form = ClientForm(request.POST)
        if form.is_valid():
            client = Client.objects.create(**form.cleaned_data)
            ClientTour.objects.create(client_id=client.pk, tour_id=tour_id)
            return redirect('main')
        else:
            print(form.errors)

    tour = Tour.objects.get(id=tour_id)
    form = ClientForm()

    return render(request, "tours/sing_up_tour.html", context={'form': form, "tour": tour})


def tour_add(request):
    if request.method == 'POST':
        form = TourForm(request.POST, request.FILES)
        if form.is_valid():
            Tour.objects.create(**form.cleaned_data)
            return redirect('main')
    else:
        form = TourForm()

    data = {
        'form': form
    }
    return render(request, "tours/add_tour.html", context=data)


def tour_edit(request, tour_id):
    """Обновление элемента по ID"""
    tour = get_object_or_404(Tour, id=tour_id)

    if request.method == 'POST':
        form = TourForm(request.POST, request.FILES, instance=tour)
        if form.is_valid():
            Tour.objects.filter(pk=tour_id).update(**form.cleaned_data)
            # form.save()
            messages.success(request, 'Данные успешно обновлены!')
            return redirect('tour_manage')
    else:
        form = TourForm(instance=tour)

    # tour = Tour.objects.get(id=tour_id)
    return render(request, "tours/edit_tour.html", context={"form": form, "tour": tour})


def tour_delete(request, tour_id):
    card = get_object_or_404(Tour, id=tour_id)
    card.delete()
    messages.success(request, f'Карточка "{card.name}" успешно удалена!')
    return redirect('tour_manage')


def tour_about(request, tour_id):
    tour = Tour.objects.get(id=tour_id)
    return render(request, "tours/about_tour.html", context={"tour": tour})


def app(request):
    apps = []
    if request.method == 'GET':

        if request.GET.get('query', '') != '':
            print("Ищем по запросу")
            apps = ClientTour.objects.select_related(
                'client',
                'tour'
            ).filter(Q(client__fio__icontains=request.GET.get('query', '')) |
                     Q(client__phone__icontains=request.GET.get('query', ''))
                     )
        else:
            print("Формируем все данные")
            apps = ClientTour.objects.select_related(
                'client',
                'tour'
            ).all()
    count_app = ClientTour.objects.select_related('client','tour').aggregate(Count('id'))
    revenue_app = ClientTour.objects.select_related('client','tour').aggregate(Sum('tour__price'))

    return render(request, "tours/app.html", context={"apps": apps, "count_app": count_app['id__count'],
                                                      "revenue_app": revenue_app['tour__price__sum']})
