from django.shortcuts import get_object_or_404, render
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view  
from rest_framework.views import APIView
from rest_framework import generics
from .models import Category, MenuItem
from .serializers import CategorySerializer, MenuItemSerializer

# Create your views here.
@api_view(['GET', 'POST'])
def menu_items(request):
    if request.method == 'GET':
        items= MenuItem.objects.select_related('category').all() #this will help in reducing the number of queries to the database by fetching the related category data in a single query.  
        serialized_items=MenuItemSerializer(items, many=True,context={'request': request})
        return Response(serialized_items.data, status=status.HTTP_200_OK)
    elif request.method == 'POST':
            serialized_items=MenuItemSerializer(data=request.data,context={'request': request})
            serialized_items.is_valid(raise_exception=True)
            serialized_items.save()
            return Response(serialized_items.validated_data, status=status.HTTP_201_CREATED)
    
@api_view()
def single_menu_item(request, pk):
    item=get_object_or_404(MenuItem, pk=pk)
    serialized_item=MenuItemSerializer(item,context={'request': request})
    return Response(serialized_item.data, status=status.HTTP_200_OK)

@api_view()
def categories_detail(request,pk):
    category=get_object_or_404(Category, pk=pk)
    serialized_category=CategorySerializer(category)
    return Response(serialized_category.data, status=status.HTTP_200_OK)


'''class MenuItemsList(APIView):
    def get(self, request):
        order= request.query_params.get('order')  
        if order:
            return Response({"message": "Hello, Get Menu for Order: "+ order}, status=status.HTTP_200_OK)  
        
        return Response({"message": "Hello, Get!"}, status=status.HTTP_200_OK)  
   
    def post(self, request):
        return Response({"title": request.data.get('title'), "price": request.data.get('price')}, status=status.HTTP_201_CREATED)  
class MenuItemsDetail(APIView):
    def get(self, request, pk):
        return Response({"message": "Hello, Get Menu Item: "+ str(pk)}, status=status.HTTP_200_OK)  
    def put(self, request, pk):
        return Response({"message": "Hello, Put Menu Item: "+request.data.get('title')}, status=status.HTTP_200_OK)  

class MenuItemsView(generics.ListCreateAPIView):
    queryset = MenuItem.objects.select_related('category').all() #this will help in reducing the number of queries 
    #to the database by fetching the related category data in a single query.
    serializer_class = MenuItemSerializer

class SingleMenuItemView(generics.RetrieveUpdateDestroyAPIView):
    queryset = MenuItem.objects.all()
    serializer_class = MenuItemSerializer '''

