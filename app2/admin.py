from django.contrib import admin
from .models import product_details,cartItem,Gallery,Billing,Order,OrderItem,UserEvent,ViewedProduct,Recommendation,Wishlist
from .models import Festival

# @admin.register(product_details)
# class ProductAdmin(admin.ModelAdmin):
#     list_display = ('title', 'price', 'category', 'virtual_try_on')
#     search_fields = ('title',)
from django.contrib import admin
from .models import product_details

@admin.register(product_details)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'category', 'price', 'stock')  # Show stock in admin list
    list_editable = ('stock',)  # Allow editing stock directly in the list
    search_fields = ('title', 'category')

admin.site.register(cartItem)
admin.site.register(Billing)

# Register your models here.


admin.site.register(Gallery)
admin.site.register(Order)
admin.site.register(OrderItem)
admin.site.register(UserEvent)
admin.site.register(ViewedProduct)
admin.site.register(Recommendation)
admin.site.register(Wishlist)
@admin.register(Festival)
class FestivalAdmin(admin.ModelAdmin):
    list_display = ('name', 'start_date', 'end_date')
    search_fields = ('name',)
