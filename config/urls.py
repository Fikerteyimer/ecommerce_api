from django.urls import path, include

urlpatterns = [
 path('api/users/', include('users.urls')),
 path('api/store/', include('store.urls')),
]
