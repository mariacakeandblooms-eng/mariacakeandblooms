from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from import_export import resources
from django.apps import apps

# Replace 'your_app_name' with your Django app name
app_models = apps.get_app_config('OrdersApp').get_models()

for model in app_models:
    # Create a dynamic resource that includes all fields
    class ModelResource(resources.ModelResource):
        class Meta:
            model = model
            fields = '__all__'  # include all fields
            export_order = '__all__'

    # Register model with ImportExportModelAdmin
    try:
        admin_class = type(
            f"{model.__name__}Admin",
            (ImportExportModelAdmin,),
            {'resource_class': ModelResource, 'list_display': [f.name for f in model._meta.fields]}
        )
        admin.site.register(model, admin_class)
    except admin.sites.AlreadyRegistered:
        pass
