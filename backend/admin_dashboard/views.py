from rest_framework.views import APIView
from rest_framework.response import Response
from users.models import User
from links.models import ShortLink
from analytics.models import LinkAnalytics
from django.db.models import Count


class AdminDashboardView(APIView):
    def get(self, request):
        # Only admin users can access this
        if not request.user.is_admin:
            return Response({'error': 'Access denied'}, status=403)
            
        # Get statistics
        total_users = User.objects.count()
        total_links = ShortLink.objects.count()
        
        # Get most clicked links
        most_clicked_links = ShortLink.objects.order_by('-total_clicks')[:10]
        
        # Format the response
        most_clicked_data = [
            {
                'short_code': link.short_code,
                'original_url': link.original_url,
                'total_clicks': link.total_clicks,
                'created_at': link.created_at
            }
            for link in most_clicked_links
        ]
        
        return Response({
            'total_users': total_users,
            'total_links': total_links,
            'most_clicked_links': most_clicked_data
        })