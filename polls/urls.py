from django.urls import path
from . import  views

urlpatterns=[
        path("signup/",views.signup,name="signup"),
        path("login/",views.login,name="login"),
        path("profile/",views.profile,name="profile"),
        path("create_todo/",views.create_todo,name="create_todo"),
        path("list_todo/",views.list_todo,name="list_todo"),
        path("get_todo/<int:todoid>/",views.get_todo,name="get_todo"),
        path("del_todo/<int:todoid>/",views.del_todo,name="del_todo"),
        path("del_todoall/",views.del_todoall,name="del_todoall"),
        path("update_todo/<int:todoid>/",views.update_todo,name="update_todo"),
        path("status_filter/",views.status_filter,name="status_filter")
        ]
