from django.shortcuts import render


def home(request):
    return render(request, "catalog/home.html")


def contacts(request):
    message_sent = False
    if request.method == "POST":
        # Здесь можно добавить логику отправки (сохранение в БД, email и т.д.)
        # Для домашки пока просто показываем сообщение об успехе
        message_sent = True

    return render(request, "catalog/contacts.html", {"message_sent": message_sent})
