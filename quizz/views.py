from django.shortcuts import render, get_object_or_404, redirect
from quizz.models import Options, Question
from quizz.utils import get_rank

def home(request):
    # Limpiamos respuestas de intentos anteriores o preguntas eliminadas
    if 'answers' in request.session:
        del request.session['answers']

    question = Question.objects.order_by('id').first()

    return render(request, 'quizz/home.html',{'question': question})
# Create your views here.

def questions_detail(request, question_id):
    question = get_object_or_404(Question, id = question_id)
    if request.method == 'POST':
        if 'answers' not in request.session:
            request.session['answers'] = {}
        request.session['answers'][str(question.id)] = request.POST.get('option')
        request.session.modified = True
        next_question = Question.objects.filter(id__gt=question.id).order_by('id').first()
        if next_question:
            return redirect('questions_details', question_id=next_question.id)
        else:
            return redirect('results')


    context = {
        'question': question,
        'options': question.options.all(),
        'nb_questions': Question.objects.count(),
        'question_number': question.get_number()
    }

    return render(request, 'quizz/questions_details.html', context)

def results(request):
    total_questions = Question.objects.count()
    answered_questions = len(request.session.get('answers', {}))

    if answered_questions != total_questions:
        return redirect('home')
    
    score = 0
    for question in Question.objects.all():
        answer = request.session['answers'][str(question.id)]
        if question.is_correct(answer):
            score += 1
    score_percent = int(score/total_questions * 100)
    rank = get_rank(score_percent)
    del request.session['answers']

    return render (request, 'quizz/results.html', {'score': score, 'title': rank['title'], 'description':rank['description']})