from django.db import models

class Record(models.Model):
    title = models.CharField(max_length=150)
    description = models.TextField()
    date_created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    
    class Meta:
        db_table = "Record"
