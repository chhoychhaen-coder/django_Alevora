from django.db import models
from ckeditor_uploader.fields import RichTextUploadingField

# Create your models here.

   

class Category(models.Model):
    CategoryName = models.CharField(max_length=100)
    CategoryImage = models.ImageField(upload_to='images/category/', null=True, blank=True)
    CategoryDetail = models.TextField(null=True, blank=True)

    def __str__(self):
        return f'{self.id} - {self.CategoryName}'
    


class Post(models.Model):
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name='posts'
    )

    title = models.CharField(max_length=200)
    content = models.TextField()

    image1 = models.ImageField(upload_to='posts/', blank=True, null=True)
    image2 = models.ImageField(upload_to='posts/', blank=True, null=True)
    image3 = models.ImageField(upload_to='posts/', blank=True, null=True)
    image4 = models.ImageField(upload_to='posts/', blank=True, null=True)

    author = models.CharField(max_length=100)
    views = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Product(models.Model):
    productName = models.CharField(max_length=200, null=True)
    categoryID = models.ForeignKey(Category, on_delete=models.CASCADE, null=True)
    price = models.CharField(max_length=200, null=True)
    productDescript =  RichTextUploadingField(null=True)
    weight = models.CharField(max_length=200, null=True)
    availability = models.CharField(max_length=200, null=True)
    shipping = models.CharField(max_length=200, null=True)
    productImage = models.ImageField(upload_to='images/Products/',null=True,blank=True)
    productDate = models.DateTimeField(auto_now_add=True, null=True)
    def __str__(self):         
        return f'{self.id} - {self.productName} - {self.categoryID.CategoryName}'
    
class Productlatest(models.Model):
    productName = models.CharField(max_length=200, null=True)
    categoryID = models.ForeignKey(Category, on_delete=models.CASCADE, null=True)
    price = models.CharField(max_length=200, null=True)
    productImage = models.ImageField(upload_to='images/Products/',null=True,blank=True)
    def __str__(self):         
        return f'{self.id} - {self.productName} - {self.categoryID.CategoryName}'
    
    
class Productcoming(models.Model):
    productName = models.CharField(max_length=200, null=True)
    categoryID = models.ForeignKey(Category, on_delete=models.CASCADE, null=True)
    price = models.CharField(max_length=200, null=True)
    productImage = models.ImageField(upload_to='images/Products/',null=True,blank=True)

    def __str__(self):         
        return f'{self.id} - {self.productName} - {self.categoryID.CategoryName}'

class ProductDetail(models.Model):
    productDetailName = models.CharField(max_length=200, null=True)
    productID = models.ForeignKey(Product, on_delete=models.CASCADE, null=True)
    Description =  RichTextUploadingField(null=True)
    Information = RichTextUploadingField(null=True)
    Reviews = RichTextUploadingField(null=True)
    productDetailDate = models.DateTimeField (auto_now_add=True, null=True)
    def __str__(self):         
        return f'{self.id} - {self.productDetailName} - {self.productID.productName}'
    
class ProductDetailImage(models.Model):
    productDetailImageName = models.CharField(max_length=200, null=True)
    productID = models.ForeignKey(Product, on_delete=models.CASCADE, null=True)
    productDetailImage = models.ImageField(upload_to='images/productDetail/',null=True,blank=True)
    imageDate = models.DateTimeField(auto_now_add=True, null=True)
    def __str__(self):         
        return f'{self.id} - {self.productDetailImageName} - {self.productID.productName}'   


class Banner(models.Model):
    productName = models.CharField(max_length=200, null=True)
    categoryID = models.ForeignKey(Category, on_delete=models.CASCADE, null=True)   
    productDescript =  RichTextUploadingField(null=True)
    productImage = models.ImageField(upload_to='images/Products/',null=True,blank=True)

    def __str__(self):         
        return f'{self.id} - {self.productName} - {self.categoryID}'
    


class ExclusiveProduct(models.Model):
    product_name = models.CharField(max_length=200, null=False, blank=False)
    product_image = models.ImageField(upload_to='images/products/', null=True, blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    discount_price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    product_description = RichTextUploadingField(null=True, blank=True)

    def __str__(self):
        return f"{self.id}-{self.product_name} - ${self.price}"
    

from django.db import models

class CategoryDealWeek(models.Model):
    categoryID = models.ForeignKey(Category, on_delete=models.CASCADE, null=True)
    CategoryDetail = models.TextField()
    CategoryImage = models.ImageField(upload_to='category_images/')

    def __str__(self):
        return self.CategoryDetail[:30]



class Productdealweek(models.Model):
    productName = models.CharField(max_length=200, null=True)
    categoryID = models.ForeignKey(Category, on_delete=models.CASCADE, null=True)
    price = models.CharField(max_length=200, null=True)
    productImage = models.ImageField(upload_to='images/Products/', null=True, blank=True)

    def __str__(self):
        if self.categoryID:
            return f'{self.id} - {self.productName} - {self.categoryID.CategoryName}'
        return f'{self.id} - {self.productName} - No Category'

   

class FooterAbout(models.Model):
    title = models.CharField(max_length=100, default="About Us")  
    description = models.TextField()  

    def __str__(self):
        return f'{self.id} - {self.title}'
    
class FooterNewsletter(models.Model):
    title = models.CharField(max_length=100, default="Newsletter")  
    description = models.TextField() 
    mailchimp_form_action = models.URLField(
        default="https://spondonit.us12.list-manage.com/subscribe/post?u=1462626880ade1ac87bd9c93a&id=92a4423d01"
    )  

    def __str__(self):
        return f'{self.id} - {self.title}'
    

class FooterInstagram(models.Model):
  
    image = models.ImageField(upload_to="footer/instagram/") 

    def __str__(self):
        return f"{self.id} - {self.image}"
    
class FooterSocial(models.Model):

    platform = models.CharField(max_length=20) 
    url = models.URLField()  

    def __str__(self):
        return f"{self.id} - {self.platform}"
    


class BillingDetail(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    country = models.CharField(max_length=100)
    address = models.CharField(max_length=255)
    town = models.CharField(max_length=100)
    postcode = models.CharField(max_length=20)
    phone = models.CharField(max_length=20)
    email = models.EmailField()
    qr_code_image = models.ImageField(upload_to='qrcodes/', null=True, blank=True)
    total = models.FloatField()
    billingDetail = models.DateTimeField(auto_now_add=True, null=True)

    def __str__(self):
        return f"{self.id} {self.first_name} {self.last_name}"
    

class BankQRCode(models.Model):
    BANK_CHOICES = [
        ('aba', 'ABA Bank'),
        ('acleda', 'ACLEDA Bank'),
        ('wing', 'Wing'),
    ]

    bank_name = models.CharField(
        max_length=20,
        choices=BANK_CHOICES,
        unique=True
    )
    qr_image = models.ImageField(upload_to='bank_qr_codes/') 

    def __str__(self):
        return f"{self.id}-{self.get_bank_name_display()}"
