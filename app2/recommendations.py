from django.db.models import Q
from .models import product_details

def festival_recommendations(festival_name):
    """Return a queryset of recommended products for a festival name."""
    if not festival_name:
        return product_details.objects.all().order_by('?')[:10]

    f = festival_name.lower()

    if "onam" in f:
        return product_details.objects.filter(
            Q(category__icontains="gold") | Q(title__icontains="traditional")
        ).order_by("?")[:10]

    if "christmas" in f or "xmas" in f:
        return product_details.objects.filter(
            Q(category__icontains="silver") | Q(title__icontains="cross") | Q(title__icontains="star")
        ).order_by("?")[:10]

    if "diwali" in f:
        return product_details.objects.filter(
            Q(category__icontains="gold") | Q(title__icontains="diamond") | Q(title__icontains="festive")
        ).order_by("?")[:10]

    if "eid" in f:
        return product_details.objects.filter(
            Q(title__icontains="crescent") | Q(category__icontains="silver") | Q(title__icontains="elegant")
        ).order_by("?")[:10]

    if "vishu" in f:
        return product_details.objects.filter(
            Q(category__icontains="gold") | Q(title__icontains="kasavu") | Q(title__icontains="traditional")
        ).order_by("?")[:10]

    # Fallback
    return product_details.objects.all().order_by("?")[:10]
