from django.shortcuts import render
from django.views.generic import View
from django.http import JsonResponse
from super_world.models import SuperHeros
from json import loads
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator

@method_decorator(csrf_exempt,name="dispatch")
class SuperHerosCreateListView(View):

    def get(self,request,*args,**kwargs):

        qs = SuperHeros.objects.all()

        result =[{"id":h.id,"name":h.name,"universe":h.universe,"powers":h.powers} for h in qs]

        return JsonResponse({"data":result,"status":"200 ok"})
    

    def post(self,request,*args,**kwargs):

        data = loads(request.body)

        SuperHeros.objects.create(**data)

        return JsonResponse({"data":"record inserted","status":"200 ok"})

@method_decorator(csrf_exempt,name="dispatch")    
class SuperHerosRetrieveUpdateDeleteView(View):

    def get(self,request,*args,**kwargs):

        id = kwargs.get("pk")

        qs = SuperHeros.objects.get(id=id)

        result =[{"id":qs.id,"name":qs.name,"universe":qs.universe,"powers":qs.powers}]

        return JsonResponse({"data":result,"status":"200 ok"})
    
    def delete(self,request,*args,**kwargs):

        id = kwargs.get("pk")

        SuperHeros.objects.get(id=id).delete()

        return JsonResponse({"data":"deleted","status":"200 ok"})
    
    def put(self,request,*args,**kwargs):

        id= kwargs.get("pk")

        data = loads(request.body)

        SuperHeros.objects.filter(id=id).update(**data)

        return JsonResponse({"data":"updated","status":"200 ok"})








