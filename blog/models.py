from django.db import models

# Create your models here.


class Blog(models.Model):
    blog_title=models.CharField(max_length=66)
    body=models.TextField()
    
    def __str__(self):
        return self.blog_title
    
    
    
class Comment(models.Model):
    title=models.ForeignKey(Blog,on_delete=models.CASCADE,related_name="comments")
    comment_content=models.TextField()
    
    def __str__(self):
        return self.title
    