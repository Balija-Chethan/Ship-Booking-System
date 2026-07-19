"""
URL Configuration for Ship Booking System.
Serves both REST APIs and Frontend HTML pages.
"""

from django.contrib import admin
from django.urls import path
from django.views.generic import TemplateView
from . import views

urlpatterns = [

    # =====================================================
    # HOME PAGE
    # =====================================================

    path("", TemplateView.as_view(template_name="index.html"), name="home"),

    # =====================================================
    # DJANGO ADMIN
    # =====================================================

    path("admin/", admin.site.urls),

    # =====================================================
    # PASSENGER MANAGEMENT
    # =====================================================

    path("passengers/", views.passenger_list_or_add, name="passenger_list_or_add"),
    path("passengers/add/", views.passenger_list_or_add, name="passenger_add"),
    path("passengers/update/<int:id>/", views.passenger_detail, name="passenger_update"),
    path("passengers/delete/<int:id>/", views.passenger_detail, name="passenger_delete"),
    path("passengers/login/", views.passenger_login, name="passenger_login"),

    # =====================================================
    # SHIP MANAGEMENT
    # =====================================================

    path("ships/", views.ship_list_or_add, name="ship_list_or_add"),
    path("ships/add/", views.ship_list_or_add, name="ship_add"),
    path("ships/update/<int:id>/", views.ship_detail, name="ship_update"),
    path("ships/delete/<int:id>/", views.ship_detail, name="ship_delete"),

    # =====================================================
    # SCHEDULE MANAGEMENT
    # =====================================================

    path("schedules/", views.schedule_list_or_add, name="schedule_list_or_add"),
    path("schedules/add/", views.schedule_list_or_add, name="schedule_add"),
    path("schedules/update/<int:id>/", views.schedule_detail, name="schedule_update"),
    path("schedules/delete/<int:id>/", views.schedule_detail, name="schedule_delete"),

    # =====================================================
    # BOOKING MANAGEMENT
    # =====================================================

    path("bookings/", views.booking_list_or_add, name="booking_list_or_add"),
    path("bookings/add/", views.booking_list_or_add, name="booking_add"),
    path("bookings/update/<int:id>/", views.booking_detail, name="booking_update"),
    path("bookings/delete/<int:id>/", views.booking_detail, name="booking_delete"),

    # =====================================================
    # PAYMENT MANAGEMENT
    # =====================================================

    path("payments/", views.payment_list_or_add, name="payment_list_or_add"),
    path("payments/add/", views.payment_list_or_add, name="payment_add"),
    path("payments/update/<int:id>/", views.payment_detail, name="payment_update"),
    path("payments/delete/<int:id>/", views.payment_detail, name="payment_delete"),

    # =====================================================
    # FRONTEND PAGES
    # =====================================================

    path("index.html", TemplateView.as_view(template_name="index.html")),
    path("login.html", TemplateView.as_view(template_name="login.html")),
    path("register.html", TemplateView.as_view(template_name="register.html")),
    path("ships.html", TemplateView.as_view(template_name="ships.html")),
    path("schedule.html", TemplateView.as_view(template_name="schedule.html")),
    path("booking.html", TemplateView.as_view(template_name="booking.html")),
    path("payment.html", TemplateView.as_view(template_name="payment.html")),
    path("passenger_dashboard.html", TemplateView.as_view(template_name="passenger_dashboard.html")),
    path("admin_dashboard.html", TemplateView.as_view(template_name="admin_dashboard.html")),
]