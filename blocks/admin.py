from django.contrib import admin
from .models import Block

@admin.register(Block)
class BlockAdmin(admin.ModelAdmin):
    list_display = ('name', 'publisher', 'category', 'rating', 'downloads', 'created_at')
    search_fields = ('name', 'publisher__username')
    list_filter = ('category', 'created_at')