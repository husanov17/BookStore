from django.db import models
from django.contrib.auth.models import User

class Category(models.Model):
    LANGUAGE_CHOICES = [
        ('uz', 'Ozbek'),
        ('ru', 'Rus'),
        ('en', 'Ingliz'),
    ]
    name = models.CharField(max_length=255, unique=True)
    language = models.CharField(max_length=2, choices=LANGUAGE_CHOICES, default='uz')

    def __str__(self):
        return f"{self.get_language_display()} - {self.name}"

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=200)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='books')
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='books/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title



class Comment(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='comments')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.book.title}"
