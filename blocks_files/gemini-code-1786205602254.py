from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from .models import Block
from .forms import BlockUploadForm

def home(request):
    blocks = Block.objects.all().order_order_by('-created_at') if hasattr(Block, 'created_at') else Block.objects.all()
    search_query = request.GET.get('q', '')
    
    if search_query:
        blocks = blocks.filter(name__icontains=search_query)

    form = None
    if request.user.is_authenticated:
        if request.method == 'POST':
            form = BlockUploadForm(request.POST, request.FILES)
            if form.is_valid():
                new_block = form.save(commit=False)
                new_block.publisher = request.user
                new_block.save()
                messages.success(request, 'تم رفع البلوك بنجاح!')
                return redirect('blocks:home')
        else:
            form = BlockUploadForm()

    context = {
        'project_title': 'ArchBlocks',
        'welcome_msg': 'أهلاً بك في منصة البلوكات المعمارية',
        'search_placeholder': 'ابحث عن بلوك...',
        'search_query': search_query,
        'blocks': blocks,
        'form': form,
    }
    return render(request, 'blocks/home.html', context)

def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'تم إنشاء الحساب وتسجيل الدخول بنجاح!')
            return redirect('blocks:home')
    else:
        form = UserCreationForm()
    return render(request, 'blocks/register.html', {'form': form})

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
    if not request.user.is_authenticated:
        return redirect('blocks:login')
    user_blocks = Block.objects.filter(publisher=request.user)
    return render(request, 'blocks/my_blocks.html', {'blocks': user_blocks})

def about(request):
    return render(request, 'blocks/about.html', {'project_title': 'ArchBlocks', 'about_text': 'منصة متخصصة في مشاركة البلوكات المعمارية.'})

def detail(request, block_id):
    block = get_object_or_404(Block, id=block_id)
    return render(request, 'blocks/detail.html', {'block': block})