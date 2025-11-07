from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from .models import ShortLink
from analytics.models import LinkAnalytics
from django.views import View
from django.utils import timezone
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
import logging

# Set up logging
logger = logging.getLogger(__name__)

@method_decorator(csrf_exempt, name='dispatch')
class RedirectView(View):
    def get(self, request, short_code):
        logger.info(f"RedirectView called with short_code: {short_code}")
        
        # Get the short link
        link = get_object_or_404(ShortLink, short_code=short_code)
        logger.info(f"Found link: {link.short_code} with {link.total_clicks} clicks")
        
        # Record analytics
        user_agent = request.META.get('HTTP_USER_AGENT', '')
        ip_address = self.get_client_ip(request)
        logger.info(f"Recording analytics - IP: {ip_address}, User Agent: {user_agent}")
        
        LinkAnalytics.objects.create(
            link=link,
            ip_address=ip_address,
            user_agent=user_agent
        )
        
        # Increment total clicks
        link.total_clicks += 1
        link.save()
        logger.info(f"Updated link clicks to: {link.total_clicks}")
        
        # Render the ad page with redirect
        context = {
            'target_url': link.original_url,
            'short_code': link.short_code
        }
        return render(request, 'links/ad_redirect.html', context)
    
    def get_client_ip(self, request):
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0]
        else:
            ip = request.META.get('REMOTE_ADDR')
        return ip