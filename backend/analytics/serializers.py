from rest_framework import serializers
from .models import LinkAnalytics
from links.serializers import ShortLinkSerializer


class LinkAnalyticsSerializer(serializers.ModelSerializer):
    class Meta:
        model = LinkAnalytics
        fields = ('id', 'ip_address', 'user_agent', 'timestamp')