from django.contrib import admin
from .models import DocumentRequest, RequestStatusHistory


@admin.register(DocumentRequest)
class DocumentRequestAdmin(admin.ModelAdmin):
    list_display = [
        'request_id', 
        'user', 
        'document_type', 
        'status', 
        'copies',
        'created_at',
        'estimated_completion'
    ]
    
    list_filter = ['status', 'document_type', 'purpose', 'created_at']
    
    search_fields = ['request_id', 'user__username', 'user__email']
    
    readonly_fields = ['request_id', 'created_at', 'updated_at', 'completed_at']
    
    fieldsets = (
        ('Request Information', {
            'fields': ('request_id', 'user', 'document_type', 'status')
        }),
        ('Details', {
            'fields': ('copies', 'purpose', 'delivery_method', 'notes')
        }),
        ('Processing', {
            'fields': ('processed_by', 'rejection_reason', 'estimated_completion')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at', 'completed_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(RequestStatusHistory)
class RequestStatusHistoryAdmin(admin.ModelAdmin):
    list_display = ['request', 'old_status', 'new_status', 'changed_by', 'changed_at']
    list_filter = ['old_status', 'new_status', 'changed_at']
    search_fields = ['request__request_id']
    readonly_fields = ['changed_at']