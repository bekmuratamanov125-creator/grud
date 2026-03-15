from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models
from phonenumber_field.modelfields import PhoneNumberField

class UserProfile(AbstractUser):
    age = models.PositiveSmallIntegerField(validators=[MinValueValidator(18),
                                                       MaxValueValidator(60)],
                                           null=True, blank=True)
    ROLE_CHOICES = (
        ('Subscriber', 'Subscriber'),
        ('Admin', 'Admin'),

    )
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='subscriber')
    phone_number = PhoneNumberField(default="+996700000000")
    avatar = models.ImageField(upload_to='avatars/', null=True, blank=True)


class Follow(models.Model):
    follower = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='following')
    following = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='followers')
    created_at = models.DateTimeField(auto_now_add=True)

class Hashtag(models.Model):
    hashtag_name = models.CharField(max_length=30, unique=True)

    def __str__(self):
        return self.hashtag_name


class Post(models.Model):
    music = models.FileField(upload_to='post_music/', null=True, blank=True)
    hashtag = models.ManyToManyField(Hashtag, blank=True)
    description = models.TextField(null=True, blank=True)
    people = models.ManyToManyField(UserProfile, blank=True)
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Post {self.id}"


class Content(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="contents")
    file = models.FileField(upload_to='post_content/')


class PostLike(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    post = models.ForeignKey(Post, on_delete=models.CASCADE)
    like = models.BooleanField(default=False)


class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="comments")
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    text = models.TextField()
    created_date = models.DateTimeField(auto_now_add=True)


class CommentLike(models.Model):
    comment = models.ForeignKey(Comment, on_delete=models.CASCADE)
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    like = models.BooleanField(default=False)

    class Meta:
        unique_together = ('comment', 'user')


class SavePost(models.Model):
    user = models.OneToOneField(UserProfile, on_delete=models.CASCADE)


class SavePostItem(models.Model):
    save_post = models.ForeignKey(SavePost, on_delete=models.CASCADE, related_name="items")
    post = models.ForeignKey(Post, on_delete=models.CASCADE)


class Story(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    file = models.FileField(upload_to="stories/")
    created_date = models.DateTimeField(auto_now_add=True)


class Chat(models.Model):
    person = models.ManyToManyField(UserProfile)
    created_date = models.DateTimeField(auto_now_add=True)

class Messages(models.Model):
    chat = models.ForeignKey(Chat, on_delete=models.CASCADE)
    author = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='images/')
    video = models.FileField(upload_to='videos/')
    message = models.TextField(null=True, blank=True)
    created_date = models.DateTimeField(auto_now_add=True)
