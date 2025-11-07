from django.contrib.auth.backends import ModelBackend
from django.contrib.auth import get_user_model
from typing import Optional

User = get_user_model()


class EmailBackend(ModelBackend):
    """
    Custom authentication backend that authenticates users by email instead of username.
    """
    
    def authenticate(self, request, username=None, password=None, **kwargs) -> Optional[User]:
        # Map username parameter to email for our custom user model
        email = username
        
        if email is None:
            email = kwargs.get('email')
            
        if email is None or password is None:
            return None
            
        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            # Run the default password hasher once to reduce the timing
            # difference between an existing and a nonexistent user.
            User().set_password(password)
            return None
        else:
            if user.check_password(password) and self.user_can_authenticate(user):
                return user
        return None