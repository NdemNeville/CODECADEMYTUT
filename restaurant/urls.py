from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    path('', views.HomepageView.as_view(), name='homepage'),

    path('contact/', views.contact_view, name='contact'),
    path('contact/success/', views.contact_success_view, name='contactsuccess'),

    path('customer/list/', views.CustomerList.as_view(), name='customerlist'),

    # ================= ORDERS =================
    path('orders/', views.OrderList.as_view(), name='orderlist'),
    path('order/create/', views.order_create, name='ordercreate'),
    path('order/<int:order_id>/', views.order_detail, name='orderdetail'),
    path('order/<int:order_id>/update/', views.update_order_status, name='updateorderstatus'),

    # ================= APPOINTMENTS =================
    path('appointment/list/', views.AppointmentList.as_view(), name='appointmentlist'),
    path('appointment/create/', views.create_appointment, name='appointmentcreate'),

    # ================= INREDIENTS =================
    path('ingredient/list/', views.IngredientList.as_view(), name='ingredientlist'),
    path('ingredient/create/', views.IngredientCreate.as_view(), name='ingredientcreate'),
    path('ingredient/<pk>/update/', views.IngredientUpdate.as_view(), name='ingredientupdate'),
    path('ingredient/<pk>/delete/', views.IngredientDelete.as_view(), name='ingredientdelete'),

    # ================= MENU ITEMS =================
    path('menu/list/', views.MenuItemList.as_view(), name='menulist'),
    path('menu_item/create/', views.MenuItemCreate.as_view(), name='menu_itemcreate'),
    path('menu_item/<pk>/update/', views.MenuItemUpdate.as_view(), name='menu_itemupdate'),
    path('menu_item/<pk>/delete/', views.MenuItemDelete.as_view(), name='menu_itemdelete'),

    # ================= PURCHASES & FINANCIAL =================
    path('purchase/list/', views.PurchaseList.as_view(), name='purchaselist'),
    path('financial/report/', views.FinancialView.as_view(), name='financialreport'),

    # ================= BAR =================
    path('bar/list/', views.Barlist.as_view(), name='barlist'),
]