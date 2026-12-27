from django.views.generic import ListView, DetailView, CreateView, TemplateView
from django.urls import reverse_lazy
from .models import Product
from .forms import AddProductForm


class HomeView(ListView):
    """Главная страница со списком товаров и пагинацией."""
    model = Product
    template_name = "catalog/home.html"
    context_object_name = "page_obj"
    paginate_by = 3


class ContactsView(TemplateView):
    """Страница контактов."""
    template_name = "catalog/contacts.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.method == "POST":
            context["message_sent"] = True
        return context


class ProductDetailView(DetailView):
    """Отображение подробной информации о товаре."""
    model = Product
    template_name = "catalog/product_detail.html"
    context_object_name = "product"


class AddProductView(CreateView):
    """Добавление нового товара."""
    model = Product
    form_class = AddProductForm
    template_name = "catalog/add_product.html"
    success_url = reverse_lazy("home")
