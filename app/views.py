from django.shortcuts import render

# Create your views here.


def HomeView(request):
    return render(request, 'home.html')

def AboutView(request):
    return render(request, 'about.html')

def ContactView(request):
    return render(request, 'contact.html')  

def CartView(request):
    return render(request, 'cart.html')

def ProductListView(request):
    return render(request, 'product_list.html')

def ProductDetailView(request):
    return render(request, 'product_detail.html')

def MyOrdersView(request):
    return render(request, 'my_orders.html')

def MyAccountView(request):
    return render(request, 'my_account.html')


