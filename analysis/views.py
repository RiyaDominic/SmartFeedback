from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.db.models import Count
from django.db.models.functions import TruncMonth
from feedback.models import Feedback

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def summary(request):
    if request.user.role != 'admin':
        return Response({'error': 'Unauthorized'}, status=403)
        
    counts = Feedback.objects.values('sentiment').annotate(count=Count('sentiment'))
    sentiment_data = {
        'Positive': 0,
        'Negative': 0,
        'Neutral': 0
    }
    for c in counts:
        sentiment = c['sentiment']
        if sentiment in sentiment_data:
            sentiment_data[sentiment] = c['count']            
            
    monthly_counts = Feedback.objects.annotate(month=TruncMonth('timestamp')).values('month', 'sentiment').annotate(c=Count('id')).order_by('month')
    
    monthly_res = {}
    for entry in monthly_counts:
        m = entry['month'].strftime('%b %Y')
        s = entry['sentiment']
        if m not in monthly_res:
            monthly_res[m] = {'Positive': 0, 'Negative': 0, 'Neutral': 0, 'month': m}
        if s in monthly_res[m]:
            monthly_res[m][s] = entry['c']
            
    # Convert monthly dictionary to list to maintain order easily in JS
    monthly_list = list(monthly_res.values())
            
    return Response({
        'overall': sentiment_data,
        'monthly': monthly_list
    })
