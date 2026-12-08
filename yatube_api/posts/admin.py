from django.contrib import admin  # type: ignore

from posts.models import Comment, Follow, Group, Post


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('pk', 'text', 'author', 'pub_date', 'group')
    list_filter = ('pub_date', 'group')
    search_fields = ('text',)


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('pk', 'text', 'author', 'post', 'created')
    search_fields = ('text',)


admin.site.register(Group)
admin.site.register(Follow)
