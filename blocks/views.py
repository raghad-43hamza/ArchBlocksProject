from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from .models import Block

def home(request):
    blocks = Block.objects.all().order_by('-created_at') if hasattr(Block, 'created_at') else Block.objects.all()
    search_query = request.GET.get('q', '')
    
    if search_query:
        blocks = blocks.filter(name__icontains=search_query)

    context = {
        'project_title': 'ArchBlocks',
        'welcome_msg': 'منصة هندسية شاملة لإدارة وتصفح البلوكات المعمارية',
        'search_placeholder': 'ابحث عن بلوك...',
        'search_query': search_query,
        'blocks': blocks,
    }
    return render(request, 'blocks/home.html', context)

def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('blocks:home')
    else:
        form = AuthenticationForm()
    return render(request, 'blocks/login.html', {'form': form})

def user_logout(request):
    logout(request)
    return redirect('blocks:home')

def my_blocks(request):
    user_blocks = Block.objects.all()
    return render(request, 'blocks/my_blocks.html', {'blocks': user_blocks})

def about(request):
    return render(request, 'blocks/about.html', {'project_title': 'ArchBlocks', 'about_text': 'منصة متخصصة في مشاركة البلوكات المعمارية.'})

def detail(request, block_id):
    block = get_object_or_404(Block, id=block_id)
    return render(request, 'blocks/detail.html', {'block': block})