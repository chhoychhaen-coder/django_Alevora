from django.shortcuts import *
from django.core.paginator import Paginator
from .models import *
from django.http import *

# Create your views here.



def karma(request):
    DTproduct = Product.objects.all()
    DTproductcoming = Productcoming.objects.all()
    DTBanner = Banner.objects.all()
    TDCategory = Category.objects.all()
    TDExclusiveProduct = ExclusiveProduct.objects.all()
    TDproductdealweek = Productdealweek.objects.all()
    DTcategorydealweek = CategoryDealWeek.objects.all()
    DTfooterabout = FooterAbout.objects.all()
    DTfooternewsletter = FooterNewsletter.objects.all()
    DTfooterinstagram = FooterInstagram.objects.all()
    DTfooterscial = FooterSocial.objects.all()
    DTproductlatest = Productlatest.objects.all()
    context = {
        'objDTproduct': DTproduct,
        'objDTproductcoming': DTproductcoming,
        'objDTBanner': DTBanner,
        'objTDCategory': TDCategory,
        'objTDExclusiveProduct': TDExclusiveProduct,
        'objTDproductdealweek': TDproductdealweek,
        'objDTcategorydealweek': DTcategorydealweek,
        'objDTfooterabout': DTfooterabout,
        'objDTfooternewsletter': DTfooternewsletter,
        'objDTfooterinstagram': DTfooterinstagram,
        'objDTfooterscial': DTfooterscial,
        'objDTproductlatest': DTproductlatest,
        
    }
    
    return render(request, 'karma/index.html', context)
def blog(request):
    DTcategory = Category.objects.all()


    DTfooterabout = FooterAbout.objects.all()
    DTfooternewsletter = FooterNewsletter.objects.all()
    DTfooterinstagram = FooterInstagram.objects.all()
    DTfooterscial = FooterSocial.objects.all()

    context = {
        'objDTcategory': DTcategory,
        'objDTfooterabout': DTfooterabout,
        'objDTfooternewsletter': DTfooternewsletter,
        'objDTfooterinstagram': DTfooterinstagram,
        'objDTfooterscial': DTfooterscial,
        
    }

    return render(request, 'karma/blog.html', context)


def cart(request):
    return render(request, 'karma/cart.html')


def add_to_cart(request, product_id):
    cart = request.session.get('cart', {})
    
    if str(product_id) in cart:
        cart[str(product_id)]['quantity'] += 1
        cart[str(product_id)]['total'] = cart[str(product_id)]['quantity'] * cart[str(product_id)]['price']
    else:
        product = Product.objects.get(id=product_id)
        cart[str(product_id)] = {
            'productName': product.productName,
            'price': float(product.price),
            'quantity': 1,
            'total': float(product.price) * 1,
            'image': product.productImage.url if product.productImage else ''
        }

    request.session['cart'] = cart
    return redirect('view_cart')


def view_cart(request):
    cart = request.session.get('cart', {})
    total_price = sum(item['price'] * item['quantity'] for item in cart.values())

    DTfooterabout = FooterAbout.objects.all()
    DTfooternewsletter = FooterNewsletter.objects.all()
    DTfooterinstagram = FooterInstagram.objects.all()
    DTfooterscial = FooterSocial.objects.all()

    context = {
        'objDTfooterabout': DTfooterabout,
        'objDTfooternewsletter': DTfooternewsletter,
        'objDTfooterinstagram': DTfooterinstagram,
        'objDTfooterscial': DTfooterscial,
        'cart': cart,
        'total_price': total_price,
    }

    return render(request, 'karma/cart.html', context)

def remove_from_cart(request, product_id):
    cart = request.session.get('cart', {})
    cart.pop(str(product_id), None)
    request.session['cart'] = cart
    return redirect('view_cart')

def checkout_view(request):
    cart = request.session.get('cart', {})

    subtotal = sum(item['price'] * item['quantity'] for item in cart.values())
    total = subtotal  
    DTfooterabout = FooterAbout.objects.all()
    DTfooternewsletter = FooterNewsletter.objects.all()
    DTfooterinstagram = FooterInstagram.objects.all()
    DTfooterscial = FooterSocial.objects.all()
    DTbankQRCode = BankQRCode.objects.all()
    
    context = {
        'cart': cart,
        'subtotal': subtotal,
        'total': total,
        'objDTfooterabout': DTfooterabout,
        'objDTfooternewsletter': DTfooternewsletter,
        'objDTfooterinstagram': DTfooterinstagram,
        'objDTfooterscial': DTfooterscial,
        'objDTbankQRCode': DTbankQRCode,
 
    }

    return render(request, 'karma/checkout.html', context)





# views.py

def update_cart(request, id):
    if request.method == "POST":
        qty = int(request.POST.get('qty'))
        cart = request.session.get('cart', {})

        if id in cart:
            cart[id]['quantity'] = qty
            cart[id]['total'] = qty * float(cart[id]['price'])

        request.session['cart'] = cart
    return redirect('view_cart')  

def delete_cart(request, id):
    cart = request.session.get('cart', {})

    if id in cart:
        del cart[id]

    request.session['cart'] = cart
    return redirect('view_cart')  


def category(request):
    DTcategory = Category.objects.all()

    DTproduct_list = Product.objects.all()   
    paginator = Paginator(DTproduct_list, 6) 

    page_number = request.GET.get('page')
    DTproduct = paginator.get_page(page_number)

    TDExclusiveProduct = ExclusiveProduct.objects.all()
    TDproductdealweek = Productdealweek.objects.all()
    DTcategorydealweek = CategoryDealWeek.objects.all()
    DTfooterabout = FooterAbout.objects.all()
    DTfooternewsletter = FooterNewsletter.objects.all()
    DTfooterinstagram = FooterInstagram.objects.all()
    DTfooterscial = FooterSocial.objects.all()

    context = {
        'objDTcategory': DTcategory,
        'objDTproduct': DTproduct,  
        'objTDExclusiveProduct': TDExclusiveProduct,
        'objTDproductdealweek': TDproductdealweek,
        'objDTcategorydealweek': DTcategorydealweek,
        'objDTfooterabout': DTfooterabout,
        'objDTfooternewsletter': DTfooternewsletter,
        'objDTfooterinstagram': DTfooterinstagram,
        'objDTfooterscial': DTfooterscial,
    }
    return render(request, 'karma/category.html', context)


def categorylist(request,cateID):
    DTcategory = Category.objects.all()

    DTproduct_list = Product.objects.all()   
    paginator = Paginator(DTproduct_list, 6) 

    page_number = request.GET.get('page')
    DTproductlist = paginator.get_page(page_number)
    DTcategory = Category.objects.all()
    DTproduct = Product.objects.filter(categoryID=cateID)
    TDExclusiveProduct = ExclusiveProduct.objects.all()
    TDproductdealweek = Productdealweek.objects.all()
    DTcategorydealweek = CategoryDealWeek.objects.all()
    DTfooterabout = FooterAbout.objects.all()
    DTfooternewsletter = FooterNewsletter.objects.all()
    DTfooterinstagram = FooterInstagram.objects.all()
    DTfooterscial = FooterSocial.objects.all()
    
    context={
        'objDTcategory': DTcategory,
        'objDTproductlist': DTproductlist,   
        'objDTcategory': DTcategory,
        'objDTproduct': DTproduct,
        'objTDExclusiveProduct': TDExclusiveProduct,
        'objTDproductdealweek': TDproductdealweek,
        'objDTcategorydealweek': DTcategorydealweek,
        'objDTfooterabout': DTfooterabout,
        'objDTfooternewsletter': DTfooternewsletter,
        'objDTfooterinstagram': DTfooterinstagram,
        'objDTfooterscial': DTfooterscial,
    }

    return render(request, 'karma/categorylist.html',context)

def checkout(request):
    return render(request, 'karma/checkout.html')
def confirmation(request):
    return render(request, 'karma/confirmation.html')
def contact(request):
    DTfooterabout = FooterAbout.objects.all()
    DTfooternewsletter = FooterNewsletter.objects.all()
    DTfooterinstagram = FooterInstagram.objects.all()
    DTfooterscial = FooterSocial.objects.all()
    context={
        'objDTfooterabout': DTfooterabout,
        'objDTfooternewsletter': DTfooternewsletter,
        'objDTfooterinstagram': DTfooterinstagram,
        'objDTfooterscial': DTfooterscial,
    }
    return render(request, 'karma/contact.html',context)
def single_blog(request,pk):
    DTcategory = Category.objects.get(id=pk)
    post = get_object_or_404(Post, id=pk)
    DTfooterabout = FooterAbout.objects.all()
    DTfooternewsletter = FooterNewsletter.objects.all()
    DTfooterinstagram = FooterInstagram.objects.all()
    DTfooterscial = FooterSocial.objects.all()

    context={
         'objDTcategory': DTcategory,
         'post': post,
        'objDTfooterabout': DTfooterabout,
        'objDTfooternewsletter': DTfooternewsletter,
        'objDTfooterinstagram': DTfooterinstagram,
        'objDTfooterscial': DTfooterscial,
     }
    return render(request, 'karma/single-blog.html',context)
def single_product(request,pk):
    TDprodactDetail = Product.objects.get(id=pk)
    TDprodactDetailimg = ProductDetailImage.objects.filter(productID=pk)
    TDprodactDetailinfo = ProductDetail.objects.get(productID=pk)
    TDproductdealweek = Productdealweek.objects.all()
    DTcategorydealweek = CategoryDealWeek.objects.all()
    DTfooterabout = FooterAbout.objects.all()
    DTfooternewsletter = FooterNewsletter.objects.all()
    DTfooterinstagram = FooterInstagram.objects.all()
    DTfooterscial = FooterSocial.objects.all()
    context = {
        'objTDprodactDetail': TDprodactDetail,
        'objTDprodactDetailimg': TDprodactDetailimg,
        'objTDprodactDetailinfo': TDprodactDetailinfo,
        'objTDproductdealweek': TDproductdealweek,
        'objDTcategorydealweek': DTcategorydealweek,
        'objDTfooterabout': DTfooterabout,
        'objDTfooternewsletter': DTfooternewsletter,
        'objDTfooterinstagram': DTfooterinstagram,
        'objDTfooterscial': DTfooterscial,

    }
    return render(request, 'karma/single-product.html', context)



def billing_add(request):
    cart = request.session.get('cart', {})
    total_price = sum(item['total'] for item in cart.values()) if cart else 0

    if request.method == "POST":
        data = request.POST
        qr_image = request.FILES.get('qr_code_image')

        # Convert total to float safely
        total_str = data.get('total', total_price)
        try:
            total = float(total_str)
        except (TypeError, ValueError):
            total = total_price

        billing = BillingDetail(
            first_name=data['first_name'],
            last_name=data['last_name'],
            country=data['country'],
            address=data['address'],
            town=data['town'],
            postcode=data['postcode'],
            phone=data['phone'],
            email=data['email'],
            qr_code_image=qr_image,
            total=total
        )
        billing.save()
        return redirect('billing_list')

    return render(request, 'karma/checkout.html', {
        'cart': cart,
        'total_price': total_price,
    })



def billing_list(request):
    billings = BillingDetail.objects.all()
    DTfooterabout = FooterAbout.objects.all()
    DTfooternewsletter = FooterNewsletter.objects.all()
    DTfooterinstagram = FooterInstagram.objects.all()
    DTfooterscial = FooterSocial.objects.all()
    context={
        'billings': billings,
        'objDTfooterabout': DTfooterabout,
        'objDTfooternewsletter': DTfooternewsletter,
        'objDTfooterinstagram': DTfooterinstagram,
        'objDTfooterscial': DTfooterscial,
    }
    return render(request, 'karma/BillingList.html', context)


