from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Product
from .serializers import ProductSerializer
import json

def get_response(success , message , status , data=None , errors=None):
    response_data = {
        'success' : success,
        'message' : message,
    }
    if data :
        response_data['data'] = data
    if errors:
        response_data['errors'] = errors
    return JsonResponse(response_data , status=status)

@csrf_exempt
def products_list_view(request):
    if request.method == 'GET':
        products = Product.objects.all()
        serializer = ProductSerializer(products , many=True)
        return get_response(True, 'Products retrieved successfully', 200, data=serializer.data)
    
    if request.method == 'POST':
        request_data = json.loads(request.body)
        serializer = ProductSerializer(data=request_data)
        if serializer.is_valid():
            serializer.save()
            return get_response(True, 'Product created successfully', 201, data=serializer.data)
        else:
            return get_response(False, 'Validation error', 400, errors=serializer.errors)
    
    return get_response(False, 'Only GET and POST methods are allowed', 405)

@csrf_exempt
def products_details_view(request , product_id):
    try:
        product = Product.objects.get(id=product_id)
    except Product.DoesNotExist:
        return get_response(False, 'Product not found', 404)
    
    if request.method == 'GET':
        serializer = ProductSerializer(product)
        return get_response(True, 'Product retrieved successfully', 200, data=serializer.data)
    
    if request.method == 'PUT':
        request_data = json.loads(request.body)
        serializer = ProductSerializer(product , data=request_data)
        if serializer.is_valid():
            serializer.save()
            return get_response(True, 'Product updated successfully', 200, data=serializer.data)
        else:
            return get_response(False, 'Validation error', 400, errors=serializer.errors)
    
    if request.method == 'PATCH':
        request_data = json.loads(request.body)
        serializer = ProductSerializer(product , data=request_data , partial=True)
        if serializer.is_valid():
            serializer.save()
            return get_response(True, 'Product updated successfully', 200, data=serializer.data)
        else:
            return get_response(False, 'Validation error', 400, errors=serializer.errors)
    
    if request.method == 'DELETE':
        serializer = ProductSerializer(instance=product)
        product.delete()
        return get_response(True, 'Product deleted successfully', 200, data=serializer.data)
    
    return get_response(False, 'Only GET, PUT, PATCH, and DELETE methods are allowed', 405)



