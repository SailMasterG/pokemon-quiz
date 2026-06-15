from django.contrib import admin
from quizz.models import Options,Question

# Register your models here.
#admin.site.register(Options)
#admin.site.register(Question)

class OptionInline(admin.TabularInline):
    model = Options

class QuestionAdmin(admin.ModelAdmin):
    inlines = [OptionInline]

admin.site.register(Question, QuestionAdmin)