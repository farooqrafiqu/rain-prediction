from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView, FormView
from django.urls import reverse_lazy
from .forms import PredictionForm
from .services import get_rain_prediction
from .models import PredictionRequest
from datetime import datetime

class PredictionView(LoginRequiredMixin, FormView):
    template_name = 'predictions/prediction.html'
    form_class = PredictionForm
    success_url = reverse_lazy('prediction-result')

    def form_valid(self, form):
        location = form.cleaned_data['location']  
        date_obj = form.cleaned_data['date']      
        date_str = date_obj.isoformat()           
        
        
        result = get_rain_prediction(location, date_str)
        
        
        if not result.get('predictions'):
            print("Warning: No predictions data received from API")
        
        PredictionRequest.objects.create(
            user=self.request.user,
            location=location,
            date_requested=date_obj,
            prediction_result=result
        )
        
        self.request.session['prediction_result'] = result
        return super().form_valid(form)

class PredictionResultView(LoginRequiredMixin, TemplateView):
    template_name = 'predictions/result.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        result = self.request.session.get('prediction_result', {})
        
        if 'date' in result:
            try:
                if isinstance(result['date'], str):
                    date_obj = datetime.strptime(result['date'], '%Y-%m-%d').date()
                else:
                    date_obj = result['date']
                
                result['formatted_date'] = date_obj.strftime('%B %d, %Y')
                result['iso_date'] = date_obj.isoformat()
            except (ValueError, TypeError, AttributeError) as e:
                result['formatted_date'] = str(result['date'])
                result['iso_date'] = str(result['date'])
        
        context['result'] = result
        return context