from django import template

register = template.Library()

@register.filter(name='highlight_search')
def highlight_search(value, query):
    """
    فلتر يقوم بتمييز كلمة البحث المدخلة من قبل العميل داخل النص
    """
    if not query:
        return value
    return value.replace(query, f"[{query}]")