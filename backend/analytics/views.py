from rest_framework.views import APIView
from rest_framework.response import Response
from .models import LinkAnalytics
from links.models import ShortLink
from .serializers import LinkAnalyticsSerializer
from django.db.models import Count
from django.shortcuts import get_object_or_404


class AnalyticsView(APIView):
    def get(self, request, short_code):
        link = get_object_or_404(ShortLink, short_code=short_code)
        
        # Get analytics data
        analytics = LinkAnalytics.objects.filter(link=link).order_by('-timestamp')
        
        # Get total clicks
        total_clicks = link.total_clicks
        
        # Get recent activity (last 10)
        recent_activity = analytics[:10]
        
        serializer = LinkAnalyticsSerializer(recent_activity, many=True)
        
        return Response({
            'link': {
                'short_code': link.short_code,
                'original_url': link.original_url,
                'total_clicks': total_clicks,
                'created_at': link.created_at
            },
            'recent_activity': serializer.data
        })