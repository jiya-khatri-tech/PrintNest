from django.contrib.auth import get_user_model, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.http import HttpResponseRedirect
from django.shortcuts import redirect, render
from django.urls import reverse
from django.utils.http import url_has_allowed_host_and_scheme

from catalog.models import WebProduct
from orders.models import WebOrder


def _safe_return_url(request, value):
    if value and url_has_allowed_host_and_scheme(
        value,
        allowed_hosts={request.get_host()},
        require_https=request.is_secure(),
    ):
        return value
    return reverse("accounts:profile")


def login_view(request):
    next_url = request.POST.get("next") or request.GET.get("next")
    if request.user.is_authenticated:
        return HttpResponseRedirect(_safe_return_url(request, next_url))

    form = AuthenticationForm(request, data=request.POST or None)
    if request.method == "POST" and form.is_valid():
        login(request, form.get_user())
        return HttpResponseRedirect(_safe_return_url(request, next_url))

    if request.method == "POST" and form.errors:
        username = form.cleaned_data.get(
            get_user_model().USERNAME_FIELD, ""
        ) if form.is_bound else ""
        if username:
            user_model = get_user_model()
            user = user_model._default_manager.filter(
                **{user_model.USERNAME_FIELD: username}
            ).first()
            if user is not None and not user.is_active:
                return render(
                    request,
                    "accounts/blocked.html",
                    {"next_url": next_url},
                    status=403,
                )

    return render(
        request,
        "accounts/login.html",
        {"form": form, "next_url": next_url},
    )


def logout_view(request):
    if request.method == "POST":
        logout(request)
    return redirect("home")


@login_required
def my_orders(request):
    orders = (
        WebOrder.objects.filter(user=request.user)
        .prefetch_related("items")
        .order_by("-created_at")
    )
    return render(request, "accounts/orders.html", {"orders": orders})


@login_required
def write_review(request):
    products = WebProduct.objects.filter(is_active=True).order_by("name")
    return render(request, "accounts/write_review.html", {"products": products})


@login_required
def my_profile(request):
    return render(request, "accounts/profile.html")


def session_expired(request):
    next_url = request.GET.get("next")
    return render(
        request,
        "accounts/session_expired.html",
        {"next_url": next_url},
        status=401,
    )


def blocked(request):
    return render(request, "accounts/blocked.html", status=403)


def access_denied(request, exception=None):
    return render(request, "accounts/access_denied.html", status=403)
