from functools import wraps
from django.shortcuts import redirect
from django.http import HttpResponseForbidden 
from django.contrib import messages 




# checks login ,if sign in => allowed to view , if not redirect to login 


def login_required(view):
    from django.contrib.auth.decorators import login_required as olr
    return olr(view)

def company_required(view):

    @wraps(view)
    def wrapper(request,*args,**kwargs):
        pass 

    


