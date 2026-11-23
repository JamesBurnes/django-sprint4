from django.core.paginator import Paginator
from django.db.models import Count
from django.utils.timezone import now

from .constants import POSTS_BY_PAGE


def get_page_obj(queryset, request):
    paginator = Paginator(queryset, POSTS_BY_PAGE)
    page_number = request.GET.get('page')
    return paginator.get_page(page_number)


def filtered_select_posts(posts, filter_published=True):
    posts = posts.annotate(comment_count=Count('comments'))

    posts = posts.select_related('author', 'category', 'location')

    if filter_published:
        posts = posts.filter(
            is_published=True,
            pub_date__lte=now(),
            category__is_published=True,
        )
    return posts.order_by('-pub_date')
