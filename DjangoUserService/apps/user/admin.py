from django.contrib import admin
from .models import User  # 导入你自己的 User 模型

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    # 列表页显示的字段，你可以按需调整
    list_display = (
        "username",
        "email",
        "telephone",
        "status",
        "gender",
        "is_staff",
        "date_joined"
    )
    # 支持按这些字段搜索用户
    search_fields = ("username", "email", "telephone")
    # 右侧筛选器，方便按状态/性别过滤
    list_filter = ("status", "gender", "is_staff")