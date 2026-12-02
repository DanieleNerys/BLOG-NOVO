from django.shortcuts import render

from blog.models import Post



def home(request):



    # Obtém todos os `post` usando filtros e ordenamento

    posts = Post.objects.filter(

        is_active=True,             # Só posts ativos

        is_deleted=False            # Nunca posts apagados

    ).order_by('-created_at')       # Ordenados pela data mais recente



    return render(

        request,

        'home.html',

        {

            'posts': posts,                 # ← Recebe todos os posts válidos

            'total_posts': posts.count(),   # ← Conta o total de posts válidos

            'show_aside': False,            # ← Oculta <aside> nesta página

        }

    )