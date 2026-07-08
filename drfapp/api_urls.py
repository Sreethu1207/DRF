from django.urls import path
from rest_framework.routers import DefaultRouter

from drfapp import views

urlpatterns = [
    path('register/',views.register,name='register'),
    path('login/',views.login,name='login'),
    path('add',views.index,name='index'),
    path('update/<int:id>/',views.student_details,name='update'),
    path('delete/<int:id>/', views.student_details, name='delete'),

    # class based view
    path('snippets',views.SnippetsList.as_view()),
    path('snippets/<int:id>/',views.SnippetsDetails.as_view()),

    # using generic class based view
    path('genericAdd',views.SnippetAdd.as_view()),
    path('genericUpdate/<int:pk>/',views.SnippetUpdate.as_view()),
]

# router=DefaultRouter()
# router.register(r'users',views.UserViewSet,basename='user')
# urlpatterns=router.urls
