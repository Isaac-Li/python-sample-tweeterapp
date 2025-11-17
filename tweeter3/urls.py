"""
tweeter3 URL Configuration
"""
from django.contrib import admin
from django.urls import path, include, re_path  # 替换旧的url导入为re_path
from rest_framework import routers

from tweeter import views

router = routers.DefaultRouter()
router.register(r'users', views.UserViewSet)
router.register(r'tweets', views.TweetViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/current/', views.current_user, name='current'),
    path('accounts/signup/', views.create_user, name='signup'),
    path('accounts/', include('django.contrib.auth.urls')),
    re_path(r'^api/', include(router.urls)),  # 将url替换为re_path
    re_path(r'^api-auth/', include('rest_framework.urls', namespace='rest_framework')),  # 将url替换为re_path
    re_path(r'^.*/$', views.index, name='index'),  # 将url替换为re_path
    re_path(r'^$', views.index, name='index'),  # 将url替换为re_path
    # configure a new url mapping for frontend.
    # path('', include('frontend.urls'))
]
