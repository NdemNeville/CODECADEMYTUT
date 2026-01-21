from django.shortcuts import redirect, render
from django.http import HttpResponse
from django.views.generic import ListView, TemplateView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from .forms import IngredientCreateForm, IngredientUpdateForm, MenuItemCreateForm, MenuItemUpdateForm, RecipeRequirementCreateForm, PurchaseCreateForm, AppointmentForm, ContactForm
from .models import Ingredient, MenuItem, RecipeRequirement, Purchase, Customer, Table, Appointment, Bar, Order
from django.urls import reverse_lazy
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.mail import send_mail

# Handling user login
def login_view(request):
    if request.method == "POST":
# capturing username and password from the submitted log in form
        username = request.POST["username"]
        password = request.POST["password"]
# verifying the user by passing username and password into the authenticate() method
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
    # Redirect to homepage after logging in successfully
            return render(request, "front_end_interface/home.html")
        else:
            context = {"error": "Invalid username or password"}
        # Aove code returns an error message if the login is unsuccessful and next line maps user back to login page
            return render(request, "registration/login.html", context)
    else:
        return render(request, "registration/login.html")


def contact_view(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            phone = form.cleaned_data['phone']
            message = form.cleaned_data['message']

            #Send email
            send_mail(f"message from {name}", message, email, ['ndemneville@gmail.com', 'ndemneville@ghotmail.com'], fail_silently=False,)
            return redirect('front_end_interface/contact_success')
    else:
        form = ContactForm()
    return render(request, 'front_end_interface/contact.html', {'form': form})


def contact_success_view(request):
    return render(request, 'contact_success_.html')


def logout_view(request):
    logout(request)
    context = {"status": "You logged out successfully!"}
    return render(request, "registration/logout.html", context)


#view for displaying the restaurant homepage
class HomepageView(LoginRequiredMixin, TemplateView):
    template_name = "front_end_interface/home.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["name"] = "Django Delight's Restaurant"
        return context


#Order List (Kitchen / Admin View)
class OrderList(LoginRequiredMixin, ListView):
    model = Order
    template_name = 'restaurant/order_list.html'
    context_object_name = "order"
    ordering = ['-order_date']


#Create Order View (Customer Places Order)
def order_create(request):
    if request.method == "POST":
        customer_name = request.POST.get("customer_name")
        drink = request.POST.get("drinks")

        if not customer_name:
            messages.error(request, "Customer name is required")
            return redirect("ordercreate")

        order = Order.objects.create(customer_name=customer_name, menu=menu_item, drinks=drink if drink else None, status="pending")

        messages.success(request, "Order placed successfully")
        return redirect("orderdetail", order.id)
    return render(request, "front_end_interface/create_order.html")


def order_detail(request, order_id):
    order = Order.objects.get(id=order_id)
    return render(request, "front_end_interface/order_detail.html", {"order": order})


def update_order_status(request, order_id):
    order = Order.objects.get(id=order_id)

    if request.method=="POST":
        status = request.POST.get("status")

        if status in dict(order.STATUS_LIST):
            order.status = status
            status.save()
            messages.success(request, "Order status updated")
        else:
            messages.error(request, "Invalid status")
    return redirect("orderlist")


#view for displaying all the ingredients in the restaurant's inventory
class IngredientList(LoginRequiredMixin, ListView):
    model = Ingredient
    template_name = "restaurant/ingredient_list.html"


#view for creating new ingredients in the restaurant's inventory
class IngredientCreate(LoginRequiredMixin, CreateView):
    model = Ingredient
    template_name = "restaurant/ingredient_create_form.html"
    form_class = IngredientCreateForm
    success_url = reverse_lazy('ingredientlist')


class IngredientUpdate(LoginRequiredMixin, UpdateView):
    model = Ingredient
    template_name = "restaurant/ingredient_update_form.html"
    form_class = IngredientUpdateForm
    success_url = "/restaurant/ingredient/list"



#view for deleting ingredients from the restaurant's inventory
class IngredientDelete(LoginRequiredMixin, DeleteView):
    model = Ingredient
    template_name = "restaurant/ingredient_delete_form.html"
    success_url = "/restaurant/ingredient/list"


def create_appointment(request):
    if request.method == "POST":
        form = AppointmentForm(request.POST)
        if form.is_valid():
            appointment = form.save(commit=False)
            appointment.customer = request.user
            appointment.save()
            messages.success(request, "Appointment created successfully!")
            return redirect("appointmentlist")
    else:
        form = AppointmentForm()
    return render(request, 'restaurant/appointment_create_form.html', {"form": form})

class Barlist(ListView):
    model = Bar
    template_name = "restaurant/bar_list.html"


#view for displaying the Menu Item's in the restaurant
class MenuItemList(LoginRequiredMixin, ListView):
    model = MenuItem
    template_name = "front_end_interface/menu.html"


class MenuItemCreate(LoginRequiredMixin ,CreateView):
    model = MenuItem
    template_name = "restaurant/menu_item_create_form.html"
    form_class = MenuItemCreateForm
    success_url = reverse_lazy('menulist')


#view for updating Menu Item's in the restaurant
class MenuItemUpdate(LoginRequiredMixin, UpdateView):
    model = MenuItem
    template_name = "restaurant/menu_item_update_form.html"
    form_class = MenuItemUpdateForm
    success_url = "/restaurant/menu/list"


#view for deleting/removing Menu Item's in the restaurant
class MenuItemDelete(LoginRequiredMixin, DeleteView):
    model = MenuItem
    template_name = "restaurant/menu_item_delete_form.html"
    success_url = "/restaurant/menu/list"


#view for displaying Purchases in the restaurant
class PurchaseList(LoginRequiredMixin, ListView):
    model = Purchase
    template_name = "restaurant/purchase_list.html"


#View for displaying profits and revenue for the restaurant
class FinancialView(LoginRequiredMixin, ListView):
    model = Purchase
    template_name = "restaurant/financial_report.html"


#View for displaying restaurant users
class CustomerList(LoginRequiredMixin, ListView):
    model = Customer
    template_name = "restaurant/customer_list.html"


class AppointmentList(LoginRequiredMixin, ListView):
    model = Appointment
    template_name = "restaurant/appointment_list.html"


class AppointmentCreate(CreateView):
    model = Appointment
    template_name = 'restaurant/appointment_create_form.html'
    form_class = AppointmentForm
