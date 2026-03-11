from rest_framework import viewsets, status, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend

from .models import DocumentRequest, RequestStatusHistory
from .serializers import (
    DocumentRequestSerializer,
    DocumentRequestCreateSerializer,
    DocumentRequestUpdateSerializer,
    RequestStatusHistorySerializer,
)
from .permissions import IsOwnerOrStaff, CanUpdateRequestStatus


class DocumentRequestViewSet(viewsets.ModelViewSet):
    """
    ViewSet for document requests.
    
    Endpoints:
    - GET /api/requests/ - List requests (filtered by role)
    - POST /api/requests/ - Create new request
    - GET /api/requests/{id}/ - Get request details
    - PATCH /api/requests/{id}/ - Update request
    - DELETE /api/requests/{id}/ - Delete request (soft delete)
    - PATCH /api/requests/{id}/update-status/ - Update status (staff only)
    """
    
    queryset = DocumentRequest.objects.all()
    permission_classes = [IsAuthenticated, IsOwnerOrStaff]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['status', 'document_type', 'purpose', 'delivery_method']
    search_fields = ['request_id', 'notes']
    ordering_fields = ['created_at', 'updated_at', 'estimated_completion']
    ordering = ['-created_at']
    
    def get_queryset(self):
        """
        Filter queryset based on user role:
        - Students: only their own requests
        - Staff/Admin: all requests
        """
        user = self.request.user
        
        if user.is_staff_member() or user.is_administrator():
            # Staff and admin can see all requests
            return DocumentRequest.objects.all().select_related(
                'user', 'processed_by'
            ).prefetch_related('status_history')
        
        # Students only see their own requests
        return DocumentRequest.objects.filter(user=user).select_related(
            'user', 'processed_by'
        ).prefetch_related('status_history')
    
    def get_serializer_class(self):
        """
        Use different serializers for different actions
        """
        if self.action == 'create':
            return DocumentRequestCreateSerializer
        elif self.action in ['update_status', 'partial_update']:
            return DocumentRequestUpdateSerializer
        return DocumentRequestSerializer
    
    def perform_create(self, serializer):
        """
        Automatically set the user when creating a request
        """
        serializer.save(user=self.request.user)
    
    def destroy(self, request, *args, **kwargs):
        """
        Soft delete: change status to cancelled instead of deleting
        """
        instance = self.get_object()
        
        # Only allow deletion if request is pending
        if instance.status not in ['pending', 'under_review']:
            return Response(
                {'detail': 'Only pending requests can be cancelled.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Update status to cancelled
        instance.status = 'cancelled'
        instance.save()
        
        # Create status history
        RequestStatusHistory.objects.create(
            request=instance,
            old_status=instance.status,
            new_status='cancelled',
            changed_by=request.user,
            notes='Request cancelled by user'
        )
        
        return Response(status=status.HTTP_204_NO_CONTENT)
    
    @action(detail=True, methods=['patch'], permission_classes=[IsAuthenticated, CanUpdateRequestStatus])
    def update_status(self, request, pk=None):
        """
        Custom endpoint for staff to update request status.
        
        PATCH /api/requests/{id}/update-status/
        Body: {
            "status": "processing",
            "notes": "Started processing the request",
            "estimated_completion": "2024-03-20"
        }
        """
        instance = self.get_object()
        old_status = instance.status
        
        serializer = DocumentRequestUpdateSerializer(
            instance,
            data=request.data,
            partial=True,
            context={'request': request}
        )
        
        if serializer.is_valid():
            serializer.save()
            
            # Create status history
            if old_status != instance.status:
                RequestStatusHistory.objects.create(
                    request=instance,
                    old_status=old_status,
                    new_status=instance.status,
                    changed_by=request.user,
                    notes=request.data.get('notes', '')
                )
            
            return Response(serializer.data)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=False, methods=['get'])
    def my_requests(self, request):
        """
        Get current user's requests.
        
        GET /api/requests/my-requests/
        """
        queryset = self.queryset.filter(user=request.user)
        queryset = self.filter_queryset(queryset)
        
        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def statistics(self, request):
        """
        Get statistics about requests.
        
        GET /api/requests/statistics/
        """
        queryset = self.get_queryset()
        
        stats = {
            'total': queryset.count(),
            'pending': queryset.filter(status='pending').count(),
            'under_review': queryset.filter(status='under_review').count(),
            'processing': queryset.filter(status='processing').count(),
            'ready': queryset.filter(status='ready').count(),
            'completed': queryset.filter(status='completed').count(),
            'rejected': queryset.filter(status='rejected').count(),
            'cancelled': queryset.filter(status='cancelled').count(),
        }
        
        return Response(stats)