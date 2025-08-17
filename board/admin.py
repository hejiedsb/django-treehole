from django.contrib import admin
from .models import Question, Choice, Member, AnonymousPost

# Register your models here.

@admin.register(AnonymousPost)
class AnonymousPostAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'created_at', 'ip_address')
    list_filter = ('created_at',)
    search_fields = ('title', 'content')
    readonly_fields = ('created_at', 'updated_at', 'ip_address')
    ordering = ('-created_at',)
    
    def has_change_permission(self, request, obj=None):
        # 只允许查看，不允许修改
        return False
    
    def has_add_permission(self, request):
        # 不允许通过admin添加
        return False

# 注册其他模型
admin.site.register(Question)
admin.site.register(Choice)
admin.site.register(Member)
