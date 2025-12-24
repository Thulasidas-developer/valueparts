from django.urls import path
from . import views
urlpatterns = [
    path('',views.home,name='home'),
    path('product/',views.product, name="product"),
    path('login',views.login_user, name="login"),
    path('logout',views.logout_user,name='logout'),
    path('register',views.register_user,name = 'register'),
    path('interior',views.interior,name='interior'),
    path('exterior',views.exterior,name='exterior'),
    path('spareparts',views.spareparts,name='spareparts'),
    path('wheels',views.wheels,name='wheels'),
    path('cartview',views.cart, name='cart'),
    path('productview/<int:pk>/',views.productview ,name='productview'),
    path('about',views.about,name='about')
]