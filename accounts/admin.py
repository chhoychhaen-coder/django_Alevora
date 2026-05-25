from django.contrib import admin
from .models import *
from django.utils.html import format_html

# Register your models here.

admin.site.site_header = "Django-FT"
admin.site.site_title = "Django-FT"
admin.site.index_title = "Django-FT"
class CategoryAdmin(admin.ModelAdmin):
    list_display = ["id","product_image_tag","CategoryName"]
    search_fields = ["CategoryName","id"]
    list_per_page = 5
    readonly_fields = ["product_image_tag"]
    

    def product_image_tag(self, obj):
        if obj.CategoryImage:
            return format_html('<img src="{}" width="50" height="50" />', obj.CategoryImage.url)
        return "No Image"  
    product_image_tag.short_description = "Image"
admin.site.register(Category,CategoryAdmin);

class ProductAdmin(admin.ModelAdmin):
    list_display = ["id","product_image_tag","productName","categoryID","price","productDate"]
    list_filter = ["productDate"]
    search_fields = ["productName","id"]
    date_hierarchy = "productDate"
    list_per_page = 5
    readonly_fields = ["product_image_tag"]
    

    def product_image_tag(self, obj):
        if obj.productImage:
            return format_html('<img src="{}" width="50" height="50" />', obj.productImage.url)
        return "No Image"
    
    product_image_tag.short_description = "Image"
    


admin.site.register(Product, ProductAdmin)
admin.site.register(ProductDetail);

class Productdetailimage(admin.ModelAdmin):
    list_display = ["id","product_image_tag","productDetailImageName","productID","imageDate"]
    list_filter = ["imageDate"]
    search_fields = ["productDetailImageName","id"]
    date_hierarchy = "imageDate"
    list_per_page = 5
    readonly_fields = ["product_image_tag"]
    

    def product_image_tag(self, obj):
        if obj.productDetailImage:
            return format_html('<img src="{}" width="50" height="50" />', obj.productDetailImage.url)
        return "No Image"  
    product_image_tag.short_description = "Image"
admin.site.register(ProductDetailImage,Productdetailimage);
admin.site.register(Productcoming);
class Bannerproduct(admin.ModelAdmin):
    list_display = ["id","product_image_tag","productName","categoryID"]
    def product_image_tag(self, obj):
        if obj.productImage:
            return format_html('<img src="{}" width="50" height="50" />', obj.productImage.url)
        return "No Image"
    
    product_image_tag.short_description = "Image"
admin.site.register(Banner,Bannerproduct);
admin.site.register(ExclusiveProduct);
admin.site.register(Productdealweek);
admin.site.register(FooterAbout);
admin.site.register(FooterNewsletter);
admin.site.register(FooterInstagram);
admin.site.register(FooterSocial);
admin.site.register(Productlatest);
class BillingDetailAdmin(admin.ModelAdmin):
    list_display = ["id","product_image_tag","first_name","last_name","email","billingDetail","total"]
    search_fields = ["first_name","id","last_name","email"]
    list_per_page = 5
    readonly_fields = ["product_image_tag"]
    

    def product_image_tag(self, obj):
        if obj.qr_code_image:
            return format_html('<img src="{}" width="50" height="50" />', obj.qr_code_image.url)
        return "No Image"  
    product_image_tag.short_description = "Image"
admin.site.register(BillingDetail,BillingDetailAdmin);
admin.site.register(BankQRCode);
admin.site.register(Post);
admin.site.register(CategoryDealWeek);




