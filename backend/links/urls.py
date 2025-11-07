from django.urls import path
from .views import CreateShortLinkView, MyLinksView, ShortLinkDetailView
from .redirect_views import RedirectView

urlpatterns = [
    path('create/', CreateShortLinkView.as_view(), name='create-link'),
    path('my-links/', MyLinksView.as_view(), name='my-links'),
    path('<str:short_code>/', ShortLinkDetailView.as_view(), name='link-detail'),
    path('r/<str:short_code>/', RedirectView.as_view(), name='redirect'),
]