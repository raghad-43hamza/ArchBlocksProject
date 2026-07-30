from django.shortcuts import render

def home(request):
    # استقبال المدخلات مباشرة من المستخدم عبر شريط البحث أو الخيارات
    user_text = request.GET.get('user_text', 'بيئتك العربية المتكاملة للإبداع الهندسي')
    selected_filter = request.GET.get('selected_filter', 'none')
    
    blocks_list = [
        {"id": 1, "name": "kinetic facade unit for modern towers", "publisher": "م. أحمد الشامي", "rating": 4.8, "downloads": 120, "category": "واجهات"},
        {"id": 2, "name": "steel framework section structural design", "publisher": "م. رغد حمزة", "rating": 4.9, "downloads": 310, "category": "إنشائي"},
        {"id": 3, "name": "prefabricated bathroom pod modules", "publisher": "م. أبرار علي", "rating": 4.2, "downloads": 45, "category": "معماري"},
        {"id": 4, "name": "parametric ceiling grid decoration", "publisher": "م. خالد ناصر", "rating": 3.9, "downloads": 10, "category": "ديكور"},
    ]

    # تصفية البلوكات إذا بحث المستخدم عن اسم معين
    search_query = request.GET.get('search', '')
    if search_query:
        blocks_list = [b for b in blocks_list if search_query.lower() in b['name'].lower()]

    context = {
        "project_title": "archblocks platform",
        "welcome_msg": user_text,  # النص الذي يدخله المستخدم
        "selected_filter": selected_filter,
        "search_query": search_query,
        "blocks": blocks_list,
        "search_placeholder": "ابحث عن بلوك معماري...",
    }
    return render(request, "blocks/home.html", context)


def my_blocks(request):
    uploaded_blocks = [
        {"id": 101, "title": "مخطط فندق 5 نجوم", "status": "مرفوع", "size": "45 MB"},
        {"id": 102, "title": "كتلة برج سكني حديث", "status": "مرفوع", "size": "120 MB"},
    ]
    downloaded_blocks = [
        {"id": 201, "title": "واجهة زجاجية مستدامة", "status": "مكتمل", "size": "15 MB"},
    ]
    downloading_blocks = [
        {"id": 301, "title": "هيكل معدني ثلاثي الأبعاد", "status": "جاري التحميل", "progress": 65},
    ]
    
    context = {
        "page_title": "لوحة إدارة البلوكات الخاصة بي",
        "uploaded": uploaded_blocks,
        "downloaded": downloaded_blocks,
        "downloading": downloading_blocks,
        "tab": request.GET.get('tab', 'uploaded')
    }
    return render(request, "blocks/my_blocks.html", context)


def detail(request, block_id):
    context = {
        "block_id": block_id,
        "page_title": f"تفاصيل البلوك رقم {block_id}",
    }
    return render(request, "blocks/detail.html", context)


def about(request):
    context = {
        "page_title": "عن المنصة",
        "about_text": "منصة ArchBlocks هي البيئة الرائدة المخصصة للمهندسين والمعماريين العرب لتبادل وتشارك الكتل والبلوكات الهندسية عالية الجودة. نهدف إلى تسريع عملية التصميم والابتكار عبر توفير مكتبات نمذجة متكاملة وسهلة الوصول للجميع. نجمع بين دقة الحلول الإنشائية وجماليات المعمار لتوفير تجربة عمل سلسة وممتعة. انضم إلينا لنبني مستقبلاً معمارياً يعكس الإبداع والاحترافية في كل مشروع.",
    }
    return render(request, "blocks/about.html", context)