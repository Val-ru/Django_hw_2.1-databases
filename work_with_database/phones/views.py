from django.shortcuts import render, redirect

from work_with_database.phones.models import Phone


def index(request):
    return redirect('catalog')


def show_catalog(request):
    template = 'catalog.html'
    phones_all = Phone.objects.all()
    sort_pages = request.GET.get('sort', '')

    if sort_pages == 'max_price':
        phones = phones_all.order_by('-price')
        context = {'phones' : phones}
        return render(request, template, context)

    elif sort_pages == 'm_prinice':
        phones = phones_all.order_by('price')
        context = {'phones' : phones}
        return render(request, template, context)

    elif sort_pages == 'name':
        phones = phones_all.order_by('name')
        context = {'phones' : phones}
        return render(request, template, context)

    context = {'phones': phones_all}
    return render(request, template, context)


def show_product(request, slug):
    template = 'product.html'
    phone = Phone.objects.get(slug=slug)
    context = {'phone': phone}
    return render(request, template, context)