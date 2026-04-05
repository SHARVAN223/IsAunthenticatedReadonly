from app.views import AccountViewSet
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r'account', AccountViewSet, basename='account')
urlpatterns = router.urls