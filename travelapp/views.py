from django.shortcuts import render
from .models import Travel
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

# Create your views here.
class AddTravelView(APIView):
    def post(self,request):
        data=request.data
        travel=Travel(
            place=data.get("place"),
            price=data.get("price"),
            date=data.get("date"),
            days=data.get("days")
        )
        travel.save()

        return Response({"AddTravel":"Successful"},status=status.HTTP_201_CREATED)
    
class TravellistView(APIView):
    def get(self,request):
        travel=Travel.objects.all()
        travellist=[]
        for i in travel:
            travelDic={}
            travelDic["place"]=i.place
            travelDic["price"]=i.price
            travelDic["date"]=i.date
            travelDic["days"]=i.days
            travellist.append(travelDic)
        return Response(travellist,status=status.HTTP_200_OK)