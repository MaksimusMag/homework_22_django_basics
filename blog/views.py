from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.core.mail import send_mail
from .models import BlogPost
from .forms import BlogPostForm


class BlogListView(ListView):
    """Список блоговых записей."""
    model = BlogPost
    template_name = "blog/blog_list.html"
    context_object_name = "posts"

    def get_queryset(self):
        return BlogPost.objects.filter(is_published=True)


class BlogDetailView(DetailView):
    """Детальная страница блоговой записи."""
    model = BlogPost
    template_name = "blog/blog_detail.html"
    context_object_name = "post"

    def get_object(self, queryset=None):
        obj = super().get_object(queryset)
        obj.views_count += 1

        # Дополнительное задание: уведомление о 100 просмотрах
        if obj.views_count == 100:
            send_mail(
                subject=f'Статья "{obj.title}" набрала 100 просмотров!',
                message=f'Поздравляем! Ваша статья "{obj.title}" достигла отметки в 100 просмотров.',
                from_email='noreply@homework.com',
                recipient_list=['maxim@example.com'],  # Замените на ваш email
                fail_silently=False,
            )

        obj.save()
        return obj


class BlogCreateView(CreateView):
    """Создание новой блоговой записи."""
    model = BlogPost
    form_class = BlogPostForm
    template_name = "blog/blog_form.html"
    success_url = reverse_lazy("blog_list")


class BlogUpdateView(UpdateView):
    """Редактирование блоговой записи."""
    model = BlogPost
    form_class = BlogPostForm
    template_name = "blog/blog_form.html"

    def get_success_url(self):
        return reverse_lazy("blog_detail", kwargs={"pk": self.object.pk})


class BlogDeleteView(DeleteView):
    """Удаление блоговой записи."""
    model = BlogPost
    template_name = "blog/blog_confirm_delete.html"
    success_url = reverse_lazy("blog_list")
