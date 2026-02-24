from django.urls import path
# from . import views
from .views import ( 
admin_login,
index,
admin_dashboard, 
update_user, 
delete_user, 
admin_logout,
save_user,
about, contact, register ,
weatherapp,

) 

urlpatterns = [
    path('', index, name='index'),
    path('about/', about, name='about'),
    path('contact/', contact, name='contact'),

    path('register/', register, name='register'),

    # Custom app
    path("admin-login/", admin_login, name="admin-login"), 
    path("admin-dashboard/", admin_dashboard, name="admin-dashboard"), 
    path("edit/<int:id>/", update_user, name="update-user"), 
    path("delete/<int:id>/", delete_user, name="delete-user"), 
    path("admin-logout/", admin_logout, name="admin-logout"), 
    path("save-user/", save_user, name="save-user"),

    # weather
    path('weather/', weatherapp, name='weatherapp'),
]
