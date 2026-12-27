from django.shortcuts import render, get_object_or_404, redirect
from .models import Order
from events.models import Event

# Create your views here.


def order_list_views(request): #CRUD 
    all_order = Order.objects.all()
    context = {"datas" : all_order}
    
    return render(request, "orders/orders_list.html", context)


def order_from(request):
    all_order = Event.objects.all()
    context = {"datas" : all_order}
    
    if request.method == "POST":
        event = get_object_or_404(Event, id=request.POST.get("event_id"))
        Order.objects.create(
            event = event,
            customer_email = request.POST.get("customer_email"),
            quantity = request.POST.get("quantity"),
        )
        return redirect("order_list_views")
    
    return render(request, "orders/orders_form.html", context)