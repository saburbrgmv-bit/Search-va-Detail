from django.db import models

class Course(models.Model):
  slug = models.SlugField()
  title = models.CharField(max_length=50)
  teacher = models.CharField(max_length=50)
  description = models.TextField()
  image = models.ImageField(upload_to='lessons/image')
  price = models.DecimalField(max_digits=10, decimal_places=2)
  create_at = models.DateTimeField(auto_now_add=True)

  def __str__(self):
    return self.title