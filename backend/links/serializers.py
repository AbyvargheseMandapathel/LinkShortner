from rest_framework import serializers
from .models import ShortLink


class ShortLinkSerializer(serializers.ModelSerializer):
    class Meta:
        model = ShortLink
        fields = ('id', 'original_url', 'short_code', 'custom_code', 'created_at', 'total_clicks')
        read_only_fields = ('short_code', 'created_at', 'total_clicks')


class ShortLinkCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = ShortLink
        fields = ('original_url', 'custom_code')
        
    def validate_custom_code(self, value):
        if value and ShortLink.objects.filter(custom_code=value).exists():
            raise serializers.ValidationError("This custom code is already taken.")
        return value
        
    def create(self, validated_data):
        user = self.context['request'].user
        custom_code = validated_data.get('custom_code')
        
        if custom_code:
            validated_data['short_code'] = custom_code
            
        short_link = ShortLink.objects.create(user=user, **validated_data)
        return short_link