from django.db import models

# Create your models here.
class Question(models.Model):
    label = models.CharField(max_length=100)
    def __str__(self):
        return self.label
    def get_number(self):
        return Question.objects.filter(id__lte=self.id).count()
    def is_correct(self, option_id):
        try:
            return self.options.get(id=option_id).is_correct
        except Options.DoesNotExist:
            return False

class Options(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name='options')
    is_correct = models.BooleanField(default=False)
    respuestas = models.CharField(max_length=100)
    def __str__(self):
        return super().__str__()