from django.db import models
from rest_framework.filters import BaseFilterBackend


class ModelFieldFilterBackend(BaseFilterBackend):
    ignored_params = {"format", "page", "ordering", "search"}

    def filter_queryset(self, request, queryset, view):
        model = queryset.model
        valid_fields = self.get_filterable_fields(model)

        filters = {}
        for key, value in request.query_params.items():
            if key in self.ignored_params or value == "":
                continue
            if key in valid_fields:
                filters[key] = value

        if not filters:
            return queryset

        return queryset.filter(**filters)

    def get_filterable_fields(self, model):
        fields = {"id"}
        for field in model._meta.get_fields():
            if isinstance(field, (models.ManyToOneRel, models.ManyToManyRel, models.OneToOneRel)):
                continue
            fields.add(field.name)
            if isinstance(field, models.ForeignKey):
                fields.add(f"{field.name}_id")
        return fields
