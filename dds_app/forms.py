from django import forms
from .models import DDSRecord, Type, Category, Subcategory

class DDSRecordForm(forms.ModelForm):
    class Meta:
        model = DDSRecord
        fields = ['created_date', 'status', 'type', 'category', 'subcategory', 'amount', 'comment']
        widgets = {
            'created_date': forms.DateInput(
                format='%Y-%m-%d',  # Формат для input type=date (YYYY-MM-DD)
                attrs={'type': 'date'}
            ),
            'status': forms.Select(attrs={'id': 'id_status'}),
            'type': forms.Select(attrs={'id': 'id_type'}),
            'category': forms.Select(attrs={'id': 'id_category'}),
            'subcategory': forms.Select(attrs={'id': 'id_subcategory'}),
            'amount': forms.NumberInput(attrs={'step': '0.01', 'min': '0.01'}),
            'comment': forms.Textarea(attrs={'rows': 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        instance = kwargs.get('instance')
        if instance and instance.pk:  # Для редактирования
            self.fields['category'].queryset = Category.objects.filter(type=instance.type)
            self.fields['subcategory'].queryset = Subcategory.objects.filter(category=instance.category)
            # Фикс для даты: явно устанавливаем initial и value в widget
            date_str = instance.created_date.strftime('%Y-%m-%d')
            self.initial['created_date'] = instance.created_date
            self.fields['created_date'].widget.attrs['value'] = date_str
        else:  # Для создания, после Submit (self.data имеет POST)
            type_id = self.data.get('type') if self.data else None
            category_id = self.data.get('category') if self.data else None
            if type_id:
                self.fields['category'].queryset = Category.objects.filter(type_id=type_id)
            else:
                self.fields['category'].queryset = Category.objects.none()  # Пустой, если Type не выбран
            if category_id:
                self.fields['subcategory'].queryset = Subcategory.objects.filter(category_id=category_id)
            else:
                self.fields['subcategory'].queryset = Subcategory.objects.none()

        # JS для динамической фильтрации (см. ниже)

    def clean(self):
        cleaned_data = super().clean()
        type_obj = cleaned_data.get('type')
        category_obj = cleaned_data.get('category')
        subcategory_obj = cleaned_data.get('subcategory')

        errors = {}

        if type_obj and category_obj and category_obj.type != type_obj:
            errors['category'] = ["Категория не относится к выбранному типу."]
        if category_obj and subcategory_obj and subcategory_obj.category != category_obj:
            errors['subcategory'] = ["Подкатегория не связана с выбранной категорией."]

        amount = cleaned_data.get('amount')
        if amount is not None and amount <= 0:
            errors['amount'] = ["Сумма должна быть положительной."]

        if errors:
            raise forms.ValidationError(errors)

        return cleaned_data