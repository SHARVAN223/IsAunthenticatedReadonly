
from .models import Account
from .serailizer import Acc_serializer
from rest_framework import generics
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from rest_framework import viewsets

    

class AccountViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticatedOrReadOnly]
    queryset = Account.objects.all()
    serializer_class = Acc_serializer
    