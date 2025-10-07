from django.contrib import admin
from .models import Status, Type, Category, Subcategory, DDSRecord

@admin.register(Status)
class StatusAdmin(admin.ModelAdmin):
    list_display = ['name']

@admin.register(Type)
class TypeAdmin(admin.ModelAdmin):
    list_display = ['name']

class SubcategoryInline(admin.TabularInline):
    model = Subcategory
    extra = 1

class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'type']
    list_filter = ['type']
    inlines = [SubcategoryInline]

admin.site.register(Category, CategoryAdmin)
admin.site.register(Subcategory)

@admin.register(DDSRecord)
class DDSRecordAdmin(admin.ModelAdmin):
    list_display = ['created_date', 'status', 'type', 'category', 'subcategory', 'amount', 'comment']
    list_filter = ['created_date', 'status', 'type', 'category', 'subcategory']
    search_fields = ['comment']
    date_hierarchy = 'created_date'