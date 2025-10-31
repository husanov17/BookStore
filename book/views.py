from django.shortcuts import get_object_or_404, render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.models import User
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Q

from .models import Book, Category, Comment

def dashboard(request):
    search_query = request.GET.get("q", "")
    books = Book.objects.all().order_by("title")
    if search_query:
        books = Book.objects.filter(Q(title__icontains=search_query) | Q(author__icontains=search_query))

    categories = Category.objects.all()

    data = {"books": books, "categories": categories, "search_query": search_query}
    return render(request, "book/index.html", context=data)


def detail(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    comments = book.comments.all().order_by("-created_at")

    if request.method == "POST" and request.user.is_authenticated:
        content = request.POST.get("content")
        if content:
            Comment.objects.create(book=book, user=request.user, content=content)
            messages.success(request, "Izoh qo‘shildi!")
            return redirect("detail", book_id=book.id)

    return render(request, "book/book.html", context={"book": book, "comments": comments})


def get_products_with_category(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    books = Book.objects.filter(category=category).order_by("title")
    return render(request, "book/category_books.html", context={"books": books, "category": category})


class LoginUserView(View):
    def get(self, request):
        return render(request, "book/login.html")

    def post(self, request):
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            messages.success(request, "Tizimga muvaffaqiyatli kirdingiz!")
            return redirect("dashboard")
        messages.error(request, "Login yoki parol noto‘g‘ri!")
        return render(request, "book/login.html")


def logout_user(request):
    logout(request)
    messages.success(request, "Tizimdan chiqdingiz.")
    return redirect("dashboard")


class RegisterUserView(View):
    def get(self, request):
        return render(request, "book/register.html")

    def post(self, request):
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")
        if password != confirm_password:
            messages.error(request, "Parollar mos emas!")
            return redirect("register_user")
        if User.objects.filter(username=username).exists():
            messages.error(request, "Foydalanuvchi nomi mavjud!")
            return redirect("register_user")
        User.objects.create_user(username=username, email=email, password=password)
        messages.success(request, "Ro‘yxatdan o‘tish muvaffaqiyatli yakunlandi!")
        return redirect("login_user")


class ChangePasswordView(LoginRequiredMixin, View):
    def get(self, request):
        return render(request, "book/reset_password.html")

    def post(self, request):
        user = request.user
        old_password = request.POST.get("old_password")
        new_password = request.POST.get("new_password")
        confirm_password = request.POST.get("confirm_password")
        if not user.check_password(old_password):
            messages.error(request, "Eski parol noto‘g‘ri!")
            return redirect("change_password")
        if new_password != confirm_password:
            messages.error(request, "Yangi parollar mos emas!")
            return redirect("change_password")
        user.set_password(new_password)
        user.save()
        messages.success(request, "Parol muvaffaqiyatli o‘zgartirildi!")
        return redirect("login_user")
