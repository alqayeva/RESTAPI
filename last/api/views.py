
from django.shortcuts import get_object_or_404
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view
from last.models import Text,Qazetci
from last.api.serializers import TextSerial,QazetciSerial





class QazetciListCreateAPIView(APIView):
    def get(self, request):
        qazetci = Qazetci.objects.filter(aktiv=True)
        serializer = QazetciSerial(qazetci, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = QazetciSerial(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)






# =========================
# Class-based API Views
class TextListCreateAPIView(APIView):
    def get(self, request):
        texts = Text.objects.filter(aktiv=True)
        serializer = TextSerial(texts, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = TextSerial(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class TextDetailAPIView(APIView):
    def get_object(self, pk):
        text_instance = get_object_or_404(Text, pk=pk)
        return text_instance

    def get(self, request, pk):
        text = self.get_object(pk=pk)
        serializer = TextSerial(text)
        return Response(serializer.data)

    def put(self, request, pk):
        text = self.get_object(pk=pk)
        serializer = TextSerial(instance=text, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        text = self.get_object(pk=pk)
        text.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# =========================
# Function-based API Views
@api_view(['GET', 'POST'])
def text_list_create_api_view(request):
    if request.method == 'GET':
        texts = Text.objects.filter(aktiv=True)
        serializer = TextSerial(texts, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = TextSerial(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'DELETE'])
def text_detail_api_view(request, pk):
    try:
        text_instance = Text.objects.get(pk=pk)
    except Text.DoesNotExist:
        return Response(
            {
                'errors': {
                    'code': 404,
                    'message': f'Boyle bir id {pk} ile ilgili text bulunamadi'
                }
            },
            status=status.HTTP_404_NOT_FOUND
        )

    if request.method == 'GET':
        serializer = TextSerial(text_instance)
        return Response(serializer.data)

    elif request.method == 'PUT':
        serializer = TextSerial(instance=text_instance, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        text_instance.delete()
        return Response(
            {
                'islem': {
                    'code': 204,
                    'message': f'Boyle bir id {pk} ile ilgili text silindi'
                }
            },
            status=status.HTTP_204_NO_CONTENT
        )