from rest_framework import serializers
from .models import MenuItem, Category
from decimal import Decimal

#Serializers helps us to convert complex data types, such as Django models, into a format that can be easily rendered into JSON,
#  XML, or other content types. It also provides deserialization, allowing us to parse incoming data and convert it 
# back into complex types after validating the data.
# Serializers also helps us in hiding the internal implementation of our models and only exposing the necessary fields to the API consumers.

class pre_MenuItemSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    title = serializers.CharField(max_length=255)
    price = serializers.DecimalField(max_digits=6, decimal_places=2)
    inventory = serializers.IntegerField()

    def create(self, validated_data):
        return MenuItem.objects.create(**validated_data)

    def update(self, instance, validated_data):
        instance.title = validated_data.get('title', instance.title)
        instance.price = validated_data.get('price', instance.price)
        instance.inventory = validated_data.get('inventory', instance.inventory)
        instance.save()
        return instance

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'slug', 'title']

class MenuItemSerializer(serializers.HyperlinkedModelSerializer):
    stock=serializers.IntegerField(source='inventory')
    price_after_tax=serializers.SerializerMethodField(method_name='calculate_tax')
    #category=CategorySerializer(read_only=True)
    category_id=serializers.IntegerField(write_only=True) 
    class Meta:
        model = MenuItem
        fields = ['id', 'title', 'price', 'stock', 'price_after_tax', 'category', 'category_id']
        depth = 1
    def calculate_tax(self, product:MenuItem):
        return product.price * Decimal(1.1)