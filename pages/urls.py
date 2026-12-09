from django.urls import path, re_path
from django.views.generic.base import RedirectView
from pages import views

urlpatterns = [
    path('favicon.ico/', RedirectView.as_view(url='/static/favicon.ico')),
    path('health/', views.health_check, name='health_check'),
    path('robots.txt', views.robots, name='robots'),
    path('scenarios/', views.scenarios, name='scenarios'),
    path('hreflang/', views.hreflang_hub, name='hreflang_hub'),
    path('hreflang/<slug:slug>/', views.hreflang_page, name='hreflang_page'),
    re_path(r'^(?P<url>.*)/$', views.handle, name='handle'),
    path('', views.index, name='index'),
]
