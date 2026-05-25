from django.urls import path
from . import views

urlpatterns = [
    path('', views.karma, name='karma'),

    path('blog/', views.blog, name='blog' ),
    path('category/',views.category, name='category'),
    path('categorylist/<int:cateID>/',views.categorylist, name='categorylist'),
    path('cart/', views.cart, name='cart' ),
    path('checkout/',views.checkout_view, name='checkout_view'),
    path('confirmation/',views.confirmation, name='confirmation'),
     path('contact/',views.contact, name='contact'),
    path('single_blog/<int:pk>/',views.single_blog, name='single_blog'),
    path('single_product/<int:pk>/',views.single_product, name='single_product'),


    path('add_to_cart/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('view_cart/', views.view_cart, name='view_cart'),
   
  



    path('cart/update/<str:id>/', views.update_cart, name='update_cart'),
    path('cart/delete/<str:id>/', views.delete_cart, name='delete_cart'),

    path('billing_add/', views.billing_add, name='billing_add'),
    path('billing_list/', views.billing_list, name='billing_list'),


]