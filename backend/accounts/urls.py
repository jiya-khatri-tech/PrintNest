from django.urls import path

from . import views

app_name = "accounts"

urlpatterns = [
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("orders/", views.my_orders, name="orders"),
    path("reviews/write/", views.write_review, name="write-review"),
    path("profile/", views.my_profile, name="profile"),
    path("session-expired/", views.session_expired, name="session-expired"),
    path("blocked/", views.blocked, name="blocked"),
    path("access-denied/", views.access_denied, name="access-denied"),
]
