from django.shortcuts import render
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from .models import GameScore

@login_required
def memory_game(request):
    return render(request, 'games/memory.html')

@login_required
def puzzle_game(request):
    return render(request, 'games/puzzle.html')

@login_required
def record_score(request):
    if request.method == 'POST':
        game_type = request.POST.get('game_type')
        score = request.POST.get('score')
        GameScore.objects.create(user=request.user, game_type=game_type, score=score)
        return JsonResponse({'status': 'success'})
    return JsonResponse({'status': 'failed'}, status=400)
