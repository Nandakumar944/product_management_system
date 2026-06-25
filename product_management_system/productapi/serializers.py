from rest_framework import serializers
from .models import Product


class ProductSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    name = serializers.CharField()
    price = serializers.IntegerField(min_value=0)
    quantity = serializers.IntegerField()
    category = serializers.CharField()

    def validate_name(self , name):
        if not name.isalpha():
            raise serializers.validationError("Enter 'name' can contain only alphabets characters")
        return name


    def create(self , validated_data):
        return Product.objects.create(**validated_data)
    
    def update(self , instance , validated_data):
        instance.name = validated_data.get('name', instance.name)
        instance.price = validated_data.get('price', instance.price)   
        instance.quantity = validated_data.get('quantity' , instance.quantity)
        instance.category = validated_data.get('category', instance.category)
        instance.save()
        return instance