from django.db import models
from django.core.validators import FileExtensionValidator

# Create your models here.
class Candidate(models.Model):
    full_name = models.CharField(max_length=200)
    dob = models.DateField()
    contact_number = models.CharField(max_length=15)
    address = models.TextField()
    education = models.CharField(max_length=200)
    graduation_year = models.IntegerField()
    experience = models.FloatField()
    skills = models.CharField(max_length=300, help_text="Comma-separated skills")
    resume = models.FileField(
        upload_to='resumes/',
        validators=[FileExtensionValidator(allowed_extensions=['pdf', 'doc', 'docx'])]
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Candidate'
        verbose_name_plural = 'Candidates'

    def __str__(self):
        return self.full_name
    