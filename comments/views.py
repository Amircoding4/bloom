from rest_framework import generics, permissions
from rest_framework.response import Response
from rest_framework.throttling import UserRateThrottle, AnonRateThrottle
from rest_framework_simplejwt.authentication import JWTAuthentication
from django.contrib.contenttypes.models import ContentType
from .models import Comment
from .serializers import CommentSerializer

# 🔹 throttle برای جلوگیری از اسپم
class CommentRateThrottle(UserRateThrottle):
    rate = '5/min'  # هر کاربر فقط ۵ نظر در دقیقه

# 🔹 ویو اصلی
class CommentListCreateAPIView(generics.ListCreateAPIView):
    serializer_class = CommentSerializer
    authentication_classes = [JWTAuthentication]

    # 🔸 اینجا مهم‌ترین تغییر:
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    throttle_classes = [CommentRateThrottle, AnonRateThrottle]

    def get_queryset(self):
        model = self.request.query_params.get('model')
        obj_id = self.request.query_params.get('id')
        ctype = ContentType.objects.get(model=model)
        return Comment.objects.filter(content_type=ctype, object_id=obj_id, approved=True)

    def perform_create(self, serializer):
        # این تابع فقط وقتی اجرا میشه که کاربر احراز هویت شده باشه
        model = self.request.data.get('model')
        obj_id = self.request.data.get('id')
        ctype = ContentType.objects.get(model=model)
        user = self.request.user  # چون فقط کاربران احراز شده به اینجا می‌رسن
        serializer.save(user=user, content_type=ctype, object_id=obj_id)
