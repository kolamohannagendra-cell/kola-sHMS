from django.urls import path
from .views import signup,login_view, user_logout
  
urlpatterns = [
    path('signup/', signup),
    path('login/', login_view),
    path('logout/', user_logout)
  ]