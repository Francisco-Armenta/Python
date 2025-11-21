from django.urls import path
from ..statics import user

urlpatterns = [
  path('sign-in', user.signIn, name='sign-in')
]