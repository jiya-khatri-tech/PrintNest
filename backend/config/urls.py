from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, include

from content.views import home, our_story

urlpatterns = [
    path('', home, name='home'),
    path('our-story/', our_story, name='our-story'),
    path('account/', include('accounts.urls')),
    path('api/public/', include('content.urls')),
    path('admin/', admin.site.urls),
    # Uncomment each app's API route as you create its urls.py file:
    # path('api/accounts/', include('accounts.urls')),
    # path('api/catalog/', include('catalog.urls')),
    # path('api/orders/', include('orders.urls')),
    # path('api/requests/', include('requests_app.urls')),
    # path('api/content/', include('content.urls')),
]

handler403 = 'accounts.views.access_denied'

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)