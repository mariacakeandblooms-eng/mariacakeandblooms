from django.shortcuts import render, redirect
from .models import Order
from .constants import WILAYAS_CITIES

def create_order(request):
    if request.method == "POST":
        Order.objects.create(
            number_of_flowers=request.POST['number_of_flowers'],
            flower_type=request.POST['flower_type'],
            flower_colors=request.POST['flower_colors'],
            cupcake_flavor=request.POST['cupcake_flavor'],
            cupcake_filling=request.POST['cupcake_filling'],
            bouquet_color=request.POST['bouquet_color'],
            occasion=request.POST['occasion'],
            event_date=request.POST['event_date'],
            card_message=request.POST.get('card_message', ''),
            first_name=request.POST['first_name'],
            family_name=request.POST['family_name'],
            phone_number=request.POST['phone_number'],
            email=request.POST.get('email', ''),
            wilaya=request.POST['wilaya'],
            city=request.POST['city'],
            special_instructions=request.POST.get('special_instructions', '')
        )
        return redirect('order_success')

    return render(request, 'order_form.html', {
        'wilayas': WILAYAS_CITIES
    })


def order_success(request):
    return render(request, 'order_success.html')
