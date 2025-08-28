from django.shortcuts import render
from .models import Modalidade, Aluno, Galeria
from .serializers import ModalidadeSerializer, AlunoSerializer, GaleriaSerializer
from rest_framework import generics

class ModalidadeList(generics.ListCreateAPIView):
    queryset = Modalidade.objects.all()
    serializer_class = ModalidadeSerializer

class ModalidadeDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Modalidade.objects.all()
    serializer_class = ModalidadeSerializer

class AlunoList(generics.ListCreateAPIView):
    queryset = Aluno.objects.all()
    serializer_class = AlunoSerializer

class AlunoDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Aluno.objects.all()
    serializer_class = AlunoSerializer

class GaleriaList(generics.ListCreateAPIView):
    queryset = Galeria.objects.all()
    serializer_class = GaleriaSerializer

class GaleriaDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Galeria.objects.all()
    serializer_class = GaleriaSerializer