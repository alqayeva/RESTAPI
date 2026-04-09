# last/api/urls.py
from django.urls import path
from last.api import views as api_views

urlpatterns = [

    path('qazetci/', api_views.QazetciListCreateAPIView.as_view(), name='qazet_list'),
    path('texts/', api_views.TextListCreateAPIView.as_view(), name='text_list'),
    path('texts/<int:pk>/', api_views.TextDetailAPIView.as_view(), name='text-detail'),

]



# class-lar ucun 


# from django.urls import path
# from last.api.views import TextListCreateAPIView, TextDetailAPIView

# urlpatterns = [
#     path('texts/', TextListCreateAPIView.as_view(), name='text_list'),
#     path('texts/<int:pk>/', TextDetailAPIView.as_view(), name='text_detail'),
# ]


