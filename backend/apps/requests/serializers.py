from rest_framework import serializers
from .models import DocumentRequest, RequestStatusHistory
from apps.users.models import User


class UserMinimalSerializer(serializers.ModelSerializer):
    """Minimal user info for request display"""
    full_name = serializers.SerializerMethodField()
    
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'full_name', 'role']
        read_only_fields = fields
    
    def get_full_name(self, obj):
        return obj.get_full_name() or obj.username


class RequestStatusHistorySerializer(serializers.ModelSerializer):
    """Serializer for status history"""
    changed_by_details = UserMinimalSerializer(source='changed_by', read_only=True)
    
    class Meta:
        model = RequestStatusHistory
        fields = [
            'id', 
            'old_status', 
            'new_status', 
            'changed_by', 
            'changed_by_details',
            'notes', 
            'changed_at'
        ]
        read_only_fields = ['changed_at']


class DocumentRequestSerializer(serializers.ModelSerializer):
    """Main serializer for document requests"""
    
    user_details = UserMinimalSerializer(source='user', read_only=True)
    processed_by_details = UserMinimalSerializer(source='processed_by', read_only=True)
    status_history = RequestStatusHistorySerializer(many=True, read_only=True)
    
    # Display values (human-readable)
    document_type_display = serializers.CharField(source='get_document_type_display', read_only=True)
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    purpose_display = serializers.CharField(source='get_purpose_display', read_only=True)
    delivery_method_display = serializers.CharField(source='get_delivery_method_display', read_only=True)
    
    # Computed fields
    processing_time = serializers.IntegerField(read_only=True)
    is_overdue = serializers.BooleanField(read_only=True)
    
    class Meta:
        model = DocumentRequest
        fields = [
            'id',
            'request_id',
            'user',
            'user_details',
            'document_type',
            'document_type_display',
            'status',
            'status_display',
            'copies',
            'purpose',
            'purpose_display',
            'delivery_method',
            'delivery_method_display',
            'notes',
            'processed_by',
            'processed_by_details',
            'rejection_reason',
            'created_at',
            'updated_at',
            'estimated_completion',
            'completed_at',
            'processing_time',
            'is_overdue',
            'status_history',
        ]
        read_only_fields = [
            'id',
            'request_id',
            'user',
            'created_at',
            'updated_at',
            'completed_at',
        ]
    
    def create(self, validated_data):
        # Set user from request context
        validated_data['user'] = self.context['request'].user
        return super().create(validated_data)
    
    def update(self, instance, validated_data):
        # Track status changes
        old_status = instance.status
        new_status = validated_data.get('status', instance.status)
        
        # Update the instance
        instance = super().update(instance, validated_data)
        
        # Create status history if status changed
        if old_status != new_status:
            RequestStatusHistory.objects.create(
                request=instance,
                old_status=old_status,
                new_status=new_status,
                changed_by=self.context['request'].user,
                notes=validated_data.get('notes', '')
            )
        
        return instance


class DocumentRequestCreateSerializer(serializers.ModelSerializer):
    """Simplified serializer for creating requests (students)"""
    
    class Meta:
        model = DocumentRequest
        fields = [
            'document_type',
            'copies',
            'purpose',
            'delivery_method',
            'notes',
        ]
    
    def create(self, validated_data):
        validated_data['user'] = self.context['request'].user
        return super().create(validated_data)


class DocumentRequestUpdateSerializer(serializers.ModelSerializer):
    """Serializer for staff to update request status"""
    
    class Meta:
        model = DocumentRequest
        fields = [
            'status',
            'processed_by',
            'rejection_reason',
            'estimated_completion',
            'notes',
        ]
    
    def validate_status(self, value):
        """Ensure proper status transitions"""
        user = self.context['request'].user
        
        # Only staff can change status
        if not user.is_staff_member() and not user.is_administrator():
            raise serializers.ValidationError("Only staff can update request status.")
        
        return value
    
    def update(self, instance, validated_data):
        # Automatically set processed_by
        if 'status' in validated_data:
            validated_data['processed_by'] = self.context['request'].user
        
        return super().update(instance, validated_data)