from django.shortcuts import render


# Create your views here.
def categories(request):

    contexts = {
        "categories": {},
    }

    return render(request, "category/categories.html", context=contexts)
