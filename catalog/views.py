from django.core.paginator import Paginator
from django.shortcuts import redirect, render

from .forms import AddProductForm
from .models import Product


def home(request):
    """Главная страница со списком товаров и пагинацией."""
    products_list = Product.objects.all()
    paginator = Paginator(products_list, 3)  # Показываем по 3 товара на странице

    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    return render(request, "catalog/home.html", {"page_obj": page_obj})


def contacts(request):
    """Страница контактов."""
    message_sent = False
    if request.method == "POST":
        message_sent = True
    return render(request, "catalog/contacts.html", {"message_sent": message_sent})


def product_detail(request, pk):
    """Отображение подробной информации о товаре."""
    product = Product.objects.get(pk=pk)
    return render(request, "catalog/product_detail.html", {"product": product})


def add_product(request):
    """Добавление нового товара."""
    if request.method == "POST":
        form = AddProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("home")
    else:
        form = AddProductForm()

    return render(request, "catalog/add_product.html", {"form": form})
