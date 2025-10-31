from django.urls import path
from book.views import (
    dashboard,
    detail,
    LoginUserView,
    logout_user,
    RegisterUserView,
    get_products_with_category,
    ChangePasswordView
)

urlpatterns = [
    path('', dashboard, name='dashboard'),
    path('detail/<int:book_id>/', detail, name="detail"),
    path('login/', LoginUserView.as_view(), name="login_user"),
    path('logout/', logout_user, name="logout_user"),
    path('register/', RegisterUserView.as_view(), name="register_user"),
    path('change-password/', ChangePasswordView.as_view(), name="change_password"),
    path('category/<int:category_id>/', get_products_with_category, name="category_products"),
]
