from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Client, Transaction
from .Serializers import ClientSerializer, TransactionSerializer


@api_view(['GET', 'POST'])
def client_list(request):
    if request.method == 'GET' :
        clients = Client.objects.all()
        serializer = ClientSerializer(clients, many= True)

        return Response(serializer.data)

    elif request.method == 'POST' :
        serializer = ClientSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

@api_view(['GET', 'PUT', 'DELETE'])
def client_list_pk(request, pk):
    try :
        client = Client.objects.get(pk=pk)

    except Client.DoesNotExist:
        return Response({'eroor': 'Client not found'}, status= status.HTTP_404_NOT_FOUND)
    
    if request.method =='GET':
        serializer = ClientSerializer(client)
        return Response(serializer.data)
    elif request.method == 'PUT':
     serializer = ClientSerializer(client, data=request.data)
     if serializer.is_valid():
         serializer.save()
         return Response(serializer.data)
     return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    elif request.method == 'DELETE':
     client.delete()
     return Response(status=status.HTTP_204_NO_CONTENT)
    

@api_view(['GET', 'POST'])
def Transaction_list(request):
   if request.method == 'GET':
      transaction = Transaction.objects.all()
      serializer = TransactionSerializer(transaction, many=True)
      return Response(serializer.data)
   elif request.method == 'POST':
      serializer = TransactionSerializer(data=request.data)
      if serializer.is_valid():
         serializer.save()
         return Response(serializer.data,status=status.HTTP_201_CREATED)
      return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

     
    
@api_view(['GET', 'PUT', 'DELETE'])
def Transaction_list_pk(request, pk):
   try :
    transaction = Transaction.objects.get(pk=pk)
   except Transaction.DoesNotExist :
      return Response({'error': 'Transaction nout found'},status=status.HTTP_404_NOT_FOUND)
   if request.method == 'GET':
      serializer = TransactionSerializer(transaction)
      return Response(serializer.data)
   elif request.method == 'PUT':
      serializer = TransactionSerializer(transaction,data=request.data)
      if serializer.is_valid():
         serializer.save()
         return Response(serializer.data)
      return Response(serializer.eroors, status=status.HTTP_400_BAD_REQUEST)
   elif request.method== 'DELETE':
      transaction.delete()
      return Response(status=status.HTTP_204_NO_CONTENT)

    

    
