from django.shortcuts import render

# Create your views here.
def items(request):
    contexts = {
        "items": "",
    }

    render(request, "cart/items.html", context=contexts)

    
def add(request, id):
    pass

    
def remove(request, id):
    pass

    
def update(request, id):
    pass

    
def clear(request):
    pass

    