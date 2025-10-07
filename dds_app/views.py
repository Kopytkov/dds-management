from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.http import JsonResponse
from .models import DDSRecord, Type, Category, Subcategory, Status
from .forms import DDSRecordForm

class DDSListView(ListView):
    model = DDSRecord
    template_name = 'dds_list.html'
    context_object_name = 'records'

    def get_queryset(self):
        queryset = super().get_queryset()
        date_from = self.request.GET.get('date_from')
        date_to = self.request.GET.get('date_to')
        status = self.request.GET.get('status')
        type_ = self.request.GET.get('type')
        category = self.request.GET.get('category')
        subcategory = self.request.GET.get('subcategory')

        if date_from:
            queryset = queryset.filter(created_date__gte=date_from)
        if date_to:
            queryset = queryset.filter(created_date__lte=date_to)
        if status:
            queryset = queryset.filter(status__id=status)
        if type_:
            queryset = queryset.filter(type__id=type_)
        if category:
            queryset = queryset.filter(category__id=category)
        if subcategory:
            queryset = queryset.filter(subcategory__id=subcategory)

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['types'] = Type.objects.all()
        context['statuses'] = Status.objects.all()
        context['categories'] = Category.objects.all()
        context['subcategories'] = Subcategory.objects.all()
        return context

class DDSCreateView(CreateView):
    model = DDSRecord
    form_class = DDSRecordForm
    template_name = 'dds_form.html'
    success_url = reverse_lazy('dds_list')

class DDSUpdateView(UpdateView):
    model = DDSRecord
    form_class = DDSRecordForm
    template_name = 'dds_form.html'
    success_url = reverse_lazy('dds_list')

class DDSDeleteView(DeleteView):
    model = DDSRecord
    success_url = reverse_lazy('dds_list')

def get_categories(request):
    type_id = request.GET.get('type_id')
    categories = Category.objects.filter(type_id=type_id).values('id', 'name')
    return JsonResponse(list(categories), safe=False)

def get_subcategories(request):
    category_id = request.GET.get('category_id')
    subcategories = Subcategory.objects.filter(category_id=category_id).values('id', 'name')
    return JsonResponse(list(subcategories), safe=False)