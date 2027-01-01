from django.shortcuts import render
from django.http import HttpResponse,JsonResponse
from django.contrib.auth.models import User
from django.views.decorators.csrf import ensure_csrf_cookie
from django.contrib.auth import authenticate
import json
import jwt
from datetime import datetime,timedelta,timezone
from django.conf import settings
from django.core.cache import cache
from .models import Todo

from pathlib import Path
from django.http import FileResponse


def swagger_ui(request):
    return render(request, "polls/swagger.html")


def openapi_spec(request):
    file_path = Path(settings.BASE_DIR) / "api_docs" / "openapi.yaml"

    return FileResponse(
        open(file_path, "rb"),
        content_type="application/yaml"
    )



@ensure_csrf_cookie
def signup(request):
    if request.method!="POST":
        return JsonResponse({"message":"Not Allowed"},status=405)
    data=json.loads(request.body)
    username=data["username"]
    email=data["email"]
    password=data["password"]
    if User.objects.filter(username=username).exists():
        return JsonResponse({"message":"Username already Exists"},status=400)

    User.objects.create_user(
    username=username,
    email=email,
    password=password
    )

    return JsonResponse({"message":"User Created Succesfully"},status=201)



def login(request):
    if request.method!="POST":
        return JsonResponse({"message":"Not Allowed"},status=405)
    
    data=json.loads(request.body)
    username=data["username"]
    password=data["password"]
    
    key=f"making_key{username}"
    attempts=cache.get(key,0)
    
    if attempts>=3:
        return JsonResponse({"message":"Too many login attempts. Please try again later after 15 minutes."},status=429)

    cache.set(key,attempts+1,timeout=900)


    user=authenticate(request,username=username,password=password)
    if user is None:
        return JsonResponse({"message":"Invalid Credentials!"},status=401)
    payload = {"user_id":user.id,
               "exp":datetime.now(timezone.utc)+timedelta(minutes=60)
            }        

    token=jwt.encode(payload,settings.SECRET_KEY,algorithm="HS256")
    return JsonResponse({"token":token})


def profile(request):
    if request.method!="GET":
        return JsonResponse({"message":"Not Allowed"},status=405)
    
    user=user_authenticate(request)


    return JsonResponse({
        "id":user.id,
        "username":user.username,
        "email":user.email
    
        })

def user_authenticate(request):
    token=request.headers.get("Authorization")

    if token is None:
        return JsonResponse({"message":"Not Allowed"},status=401)
    bearer=token.split(" ")
    if len(bearer)!=2 or bearer[0]!="Bearer":
        return JsonResponse({"message":"Not Allowed"},status=401)

    token=bearer[1]
    payload=jwt.decode(
            token,
            settings.SECRET_KEY,
            algorithms=["HS256"]
            )
    user=User.objects.get(id=payload["user_id"]) 
    return user

def create_todo(request):
    if request.method!="POST":
        return JsonResponse({"message":"Not Allowed"},status=405)

    user=user_authenticate(request)
    data=json.loads(request.body)
    title=data["title"]
    request.POST.get("title")

    description=data["description"]
    Todo.objects.create(
            user=user,
            title=title,
            description=description
            )
    return JsonResponse({"message":"Sucessful"},status=201)




def list_todo(request):
    if request.method!="GET":
        return JsonResponse({"message":"Not Allowed"},status=405)

    user=user_authenticate(request)
    to_do_list=Todo.objects.filter(user=user)
    return JsonResponse(list(to_do_list.values()),safe=False)
    

def get_todo(request,todoid):

    if request.method!="GET":
        return JsonResponse({"message":"Not Allowed"},status=405)

    user=user_authenticate(request)
    singletodo=Todo.objects.get(id=todoid,user=user)

    return JsonResponse({
            "id":singletodo.id,
            "title":singletodo.title,
            "description":singletodo.description,
            "completed":singletodo.completed

            })

def del_todo(request,todoid):
    if request.method!="DELETE":
        return JsonResponse({"message":"Not Allowed"},status=405)

    user=user_authenticate(request)
    deltodo=Todo.objects.get(id=todoid,user=user)
    deltodo.delete()
    return JsonResponse({"message":"Deleted Sucessfully"},status=200)


def del_todoall(request):
    if request.method!="DELETE":
        return JsonResponse({"message":"Not Allowed"},status=405)

    user=user_authenticate(request)
    deltodo=Todo.objects.filter(user=user)
    deltodo.delete()
    return JsonResponse({"message":"Deleted Sucessfully"},status=200)


def update_todo(request,todoid):
    if request.method!="PUT":
        return JsonResponse({"message":"Not Allowed"},status=405)
    user=user_authenticate(request)
    updateto=Todo.objects.get(id=todoid,user=user)
    data=json.loads(request.body)
    updateto.completed=data["completed"]
    updateto.save()
    return JsonResponse({"message":"Updation Successful"},status=200)
    
def status_filter(request):
    if request.method!="GET":
        return JsonResponse({"message":"Not Allowed"},status=405)
    user=user_authenticate(request)
    status=Todo.objects.filter(user=user)
    completed=request.GET.get("completed")
    if completed is not None:
        if completed.lower() not in ("true","false"):
            return JsonResponse({"message":"Invalid Parameter"},status=400)
    status=status.filter(completed=completed.lower()=="true")
    return JsonResponse(list(status.values()),safe=False)
     












    









