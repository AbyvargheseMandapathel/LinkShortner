from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import ShortLink
from .serializers import ShortLinkSerializer, ShortLinkCreateSerializer
from django.shortcuts import get_object_or_404


class CreateShortLinkView(APIView):
    def post(self, request):
        serializer = ShortLinkCreateSerializer(data=request.data, context={'request': request})
        if serializer.is_valid():
            short_link = serializer.save()
            return Response(ShortLinkSerializer(short_link).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class MyLinksView(APIView):
    def get(self, request):
        links = ShortLink.objects.filter(user=request.user)
        serializer = ShortLinkSerializer(links, many=True)
        return Response(serializer.data)


class ShortLinkDetailView(APIView):
    def get(self, request, short_code):
        # Check if it's a custom code first
        link = get_object_or_404(ShortLink, short_code=short_code)
        serializer = ShortLinkSerializer(link)
        return Response(serializer.data)