from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse
from .forms import contact_form
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login
from django.contrib import messages
# Create your views here.

def mypage(request):
    return HttpResponse("heloooooo")

def mypage1(request):
    return render(request,"demo.html")
def index(request):
    return render(request,"index.html")
def ring(request):
    return render(request,"ring.html")
def neck(request):
    return render(request,"neck.html")
def ear(request):
    return render(request,"ear.html")
# def products(request):
#     return render(request,"products.html")
# def product(request):
#     return render(request,"product.html")
def bracelet(request):
    return render(request,"bracelet.html")
def contact(request):
    if request.method=='POST':
        form=contact_form(request.POST)
        if form.is_valid():
            form.save()
            return redirect('contact')
    else:
        form=contact_form()
    return render(request,'contact.html',{ "form":form})
    
    
        
    return render(request,"contact.html")

# def signup(request):
#     if request.method=='POST':
#         fullname=request.POST['fullname']
#         email=request.POST['email']
#         passwd=request.POST['passwd']
#         if User.objects.filter(username=fullname).exists():
#             messages.error(request,"username already exists")
#         if User.objects.filter(email=email).exists():
#             messages.error(request,"username already exists")
#         user=User.objects.create_user(username=fullname,email=email,password=passwd)
#         user.save()
#         messages.success(request,"Registration successfull")
#         return redirect('image_list')


#     return render(request,"signup.html")


from django.contrib.auth import login

def signup(request):
    if request.method == 'POST':
        fullname = request.POST['fullname']
        email = request.POST['email']
        passwd = request.POST['passwd']

        if User.objects.filter(username=fullname).exists():
            messages.error(request, "Username already exists")
            return redirect('signup')

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already exists")
            return redirect('signup')

        user = User.objects.create_user(
            username=fullname,
            email=email,
            password=passwd
        )
        user.save()

        login(request, user)   # ✅ IMPORTANT

        messages.success(request, "Registration successful")
        return redirect('image_list')

    return render(request, "signup.html")




from django.contrib.auth import authenticate, login as auth_login
from django.contrib.auth.models import User
from django.shortcuts import render, redirect
from django.contrib import messages

def user_login(request):   # ✔ rename the view (not "login")
    if request.method == 'POST':
        email = request.POST['email']
        password = request.POST['password']

        try:
            user_obj = User.objects.get(email=email)
            username = user_obj.username
            user = authenticate(request, username=username, password=password)
        except User.DoesNotExist:
            user = None

        if user is not None:
            auth_login(request, user)  # ✔ now works correctly
            messages.success(request, "Welcome back to Leonora Jewels!")
            return redirect('image_list')
        else:
            messages.error(request, "Invalid email or password.")
            return render(request, "login.html")

    return render(request, "login.html")


def logout(request):
    auth_logout(request)
    messages.success(request, "You have been logged out successfully.")
    return redirect('user_login')


def about(request):
    return render(request,"about.html")

from django.contrib.auth import logout as auth_logout
from django.contrib import messages
from django.shortcuts import redirect

 # redirect to your login page
from .models import product_details,cartItem
def image_list(request):
    images=product_details.objects.all()
    return render(request,'products.html',{'images' :images})
def image_list_1(request):
    images=product_details.objects.all()
    return render(request,'neck.html',{'images' :images})

# def singleproduct(request,id):
#     image=get_object_or_404(product_details,id=id)
#     return render(request,"product.html",{"image":image})

from .models import Wishlist

def singleproduct(request, id):
    image = get_object_or_404(product_details, id=id)

    in_wishlist = False
    if request.user.is_authenticated:
        in_wishlist = Wishlist.objects.filter(
            user=request.user,
            product=image
        ).exists()

    return render(request, "product.html", {
        "image": image,
        "in_wishlist": in_wishlist
    })


from django.shortcuts import render, redirect, get_object_or_404
from .models import cartItem, product_details
from django.contrib.auth.decorators import login_required

from django.shortcuts import render, redirect, get_object_or_404
# from .models import cartItem, product_details
# @login_required(login_url='login')
# def cart(request):
#     cart_items = cartItem.objects.all()

#     subtotal = sum(item.product.price * item.quantity for item in cart_items)
#     shipping = 10 if subtotal > 0 else 0
#     total = subtotal + shipping

#     return render(request, "cart.html", {
#         'cart_items': cart_items,
#         'subtotal': subtotal,
#         'shipping': shipping,
#         'total': total,
#     })
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import cartItem

from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import cartItem

@login_required(login_url='user_login')
def cart(request):
    cart_items = cartItem.objects.filter(user=request.user)

    subtotal = sum(item.product.price * item.quantity for item in cart_items)
    shipping = 10 if subtotal > 0 else 0
    total = subtotal + shipping

    return render(request, "cart.html", {
        'cart_items': cart_items,
        'subtotal': subtotal,
        'shipping': shipping,
        'total': total,
    })

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import cartItem, product_details

@login_required(login_url='user_login')
def cart(request):
    cart_items = cartItem.objects.filter(user=request.user)
    subtotal = sum(item.product.price * item.quantity for item in cart_items)
    shipping = 10 if subtotal > 0 else 0
    total = subtotal + shipping

    return render(request, "cart.html", {
        'cart_items': cart_items,
        'subtotal': subtotal,
        'shipping': shipping,
        'total': total,
    })


@login_required(login_url='user_login')
def add_to_cart(request, product_id):
    product = get_object_or_404(product_details, id=product_id)

    # Get or create cart item for this user
    cart_item, created = cartItem.objects.get_or_create(user=request.user, product=product)
    if not created:
        cart_item.quantity += 1
        cart_item.save()

    return redirect('cart')


@login_required(login_url='user_login')
def update_cart(request, item_id):
    item = get_object_or_404(cartItem, id=item_id, user=request.user)
    if request.method == "POST":
        item.quantity = int(request.POST.get("quantity"))
        item.save()
    return redirect('cart')


@login_required(login_url='user_login')
def remove_cart_item(request, item_id):
    cart_item = get_object_or_404(cartItem, id=item_id, user=request.user)
    cart_item.delete()
    return redirect('cart')

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Wishlist, product_details

@login_required
def add_to_wishlist(request, product_id):
    product = get_object_or_404(product_details, id=product_id)

    # Prevent duplicates
    wishlist_item, created = Wishlist.objects.get_or_create(
        user=request.user,
        product=product
    )

    if created:
        messages.success(request, "Added to wishlist ❤️")
    else:
        messages.info(request, "Already in wishlist!")

    return redirect('wishlist')


from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.contrib import messages
from .models import product_details, Wishlist


# @login_required
# def add_to_wishlist(request, product_id):
#     product = get_object_or_404(product_details, id=product_id)

#     Wishlist.objects.get_or_create(
#         user=request.user,
#         product=product
#     )

#     return redirect('wishlist')
# from django.contrib.auth.decorators import login_required

# @login_required(login_url='user_login')
# def add_to_wishlist(request, product_id):
#     if request.method == "POST":
#         print("POST HIT")

#         product = get_object_or_404(product_details, id=product_id)

#         Wishlist.objects.get_or_create(
#             user=request.user,
#             product=product
#         )

#     return redirect('singleproduct', id=product_id)



@login_required(login_url='user_login')
def wishlist(request):
    items = Wishlist.objects.filter(user=request.user)
    return render(request, "wishlist.html", {"items": items})


@login_required(login_url='user_login')
def remove_from_wishlist(request, product_id):
    item = get_object_or_404(Wishlist, user=request.user, product_id=product_id)
    item.delete()
    messages.success(request, "Removed from wishlist ❌")
    return redirect('wishlist')


from django.db.models import Q
from django.db.models import Q

def search(request):
    query = request.GET.get('q', '').strip().lower()
    products = product_details.objects.none()

    if query:
        words = query.split()  # Split query into individual words

        # Flags to detect if the query mentions rings or earrings
        ring_flag = any('ring' in word for word in words) and not any('earring' in word for word in words)
        earring_flag = any('earring' in word for word in words)

        if ring_flag:
            # Match any title containing ring or rings
            products = product_details.objects.filter(
                title__iregex=r'\b(ring|rings)\b'
            )
        elif earring_flag:
            # Match any title containing earring or earrings
            products = product_details.objects.filter(
                title__iregex=r'\b(earring|earrings)\b'
            )
        else:
            # General search: category exact match or title contains query
            products = product_details.objects.filter(
                Q(category__iexact=query) |
                Q(title__icontains=query)
            )

    return render(request, 'search.html', {'products': products})


from django.shortcuts import render, redirect
from .forms import DeliveryDetailsForm
from .models import cartItem  # Assuming CartItem exists
from django.contrib.auth.decorators import login_required

# views.py
from django.shortcuts import render

from django.shortcuts import render, redirect
from .forms import DeliveryDetailsForm
# from shop.models import cartItem  # Adjust if needed

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.conf import settings
import razorpay

from .models import cartItem, Billing, Order, OrderItem
from .forms import DeliveryDetailsForm

# ------------------------ Checkout ------------------------ #
@login_required(login_url='user_login')
def checkout(request):
    cart_items = cartItem.objects.filter(user=request.user)
    subtotal = sum(item.product.price * item.quantity for item in cart_items)
    shipping = 10 if subtotal > 0 else 0
    total_price = subtotal + shipping

    if request.method == 'POST':
        form = DeliveryDetailsForm(request.POST)
        if form.is_valid():
            delivery = form.save(commit=False)
            delivery.user = request.user
            delivery.save()

            # ✅ NO ORDER CREATED HERE

            # Redirect to payment page / order summary
            return redirect('order_summary')
    else:
        form = DeliveryDetailsForm()

    context = {
        'cart_items': cart_items,
        'subtotal': subtotal,
        'shipping': shipping,
        'total_price': total_price,
        'form': form
    }
    return render(request, 'checkout.html', context)

# ------------------------ Order Summary ------------------------ #
@login_required(login_url='user_login')
def order_summary(request):
    cart_items = cartItem.objects.filter(user=request.user)
    if not cart_items.exists():
        messages.error(request, "Your cart is empty. Add items before checkout.")
        return redirect('cart')

    total_price = sum(item.product.price * item.quantity for item in cart_items)
    if total_price <= 0:
        messages.error(request, "Invalid order amount.")
        return redirect('cart')

    delivery = Billing.objects.filter(user=request.user).last()

    client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))
    amount = int(total_price * 100)  # Amount in paise

    razorpay_order = client.order.create({
        "amount": amount,
        "currency": "INR",
        "payment_capture": 1
    })

    # Pass Razorpay order details to frontend
    return render(request, "order_summary.html", {
        "cart_items": cart_items,
        "total_price": total_price,
        "delivery": delivery,
        "razorpay_key": settings.RAZORPAY_KEY_ID,
        "razorpay_order_id": razorpay_order["id"],
        "amount": amount
    })

# @login_required(login_url='user_login')
# def payment_success(request):
#     cart_items = cartItem.objects.filter(user=request.user)

#     if not cart_items.exists():
#         return redirect('cart')

#     total = sum(item.product.price * item.quantity for item in cart_items)

#     order = Order.objects.create(
#         user=request.user,
#         total_amount=total
#     )

#     order_items = []
#     for item in cart_items:
#         order_item = OrderItem.objects.create(
#             order=order,
#             product=item.product,
#             quantity=item.quantity,
#             price=item.product.price
#         )
#         order_items.append(order_item)

#     cart_items.delete()

#     return render(request, "payment_receipt.html", {
#         "order": order,
#         "order_items": order_items
#     })


@login_required(login_url='user_login')
def payment_success(request):
    cart_items = cartItem.objects.filter(user=request.user)

    if not cart_items.exists():
        return redirect('cart')

    # Calculate totals
    subtotal = sum(item.product.price * item.quantity for item in cart_items)
    shipping = 10 if subtotal > 0 else 0
    grand_total = subtotal + shipping

    # Create Order
    order = Order.objects.create(
        user=request.user,
        total_amount=grand_total,
        status='Paid'
    )

    # Create OrderItems
    for item in cart_items:
        OrderItem.objects.create(
            order=order,
            product=item.product,
            quantity=item.quantity,
            price=item.product.price
        )

    # Clear cart
    cart_items.delete()

    # Pass totals to template
    context = {
        "order": order,
        "subtotal": subtotal,
        "shipping": shipping,
        "grand_total": grand_total
    }

    return render(request, "payment_receipt.html", context)

# ------------------------ Order History ------------------------ #

@login_required(login_url='user_login')
def order_history(request):
    orders = Order.objects.filter(user=request.user).order_by('-order_date')
    return render(request, "order_history.html", {'orders': orders})



def generate_recommendations(user):
    recommended = []

    # 1. Based on events
    events = UserEvent.objects.filter(user=user)
    for e in events:
        if e.event_type == "birthday":
            recommended += product_details.objects.filter(title__icontains="gift")
        elif e.event_type == "anniversary":
            recommended += product_details.objects.filter(title__icontains="ring")
        elif e.event_type == "wedding":
            recommended += product_details.objects.filter(price__gte=2000)

    # 2. Based on wishlist similarity
    wishlist_items = Wishlist.objects.filter(user=user).values_list("product", flat=True)
    if wishlist_items:
        recommended += product_details.objects.exclude(id__in=wishlist_items)[:5]

    # 3. Based on browsing history
    viewed = ViewedProduct.objects.filter(user=user).values_list("product", flat=True)
    if viewed:
        recommended += product_details.objects.exclude(id__in=viewed)[:5]

    # Remove duplicates
    seen = set()
    final_list = []
    for r in recommended:
        if r.id not in seen:
            final_list.append(r)
            seen.add(r.id)

    return final_list[:10]
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

# Import models
from .models import (
    UserEvent,
    ViewedProduct,
    Wishlist,
    Recommendation,
    OrderItem,
)

# Import your custom recommendation generator
# from .recommendations import generate_recommendations



@login_required
def recommendation_page(request):
    user = request.user

    # Generate recommended product list
    products = generate_recommendations(user)

    # Clear old recommendations and store new ones
    Recommendation.objects.filter(user=user).delete()
    for p in products:
        Recommendation.objects.create(
            user=user,
            product=p,
            reason="Personalized suggestion based on your activity"
        )

    # Identify which data sources influenced recommendations
    reasons = []

    if UserEvent.objects.filter(user=user).exists():
        reasons.append("✔ Based on your upcoming events (Birthday, Anniversary, Wedding).")

    if Wishlist.objects.filter(user=user).exists():
        reasons.append("✔ Based on items from your wishlist.")

    if ViewedProduct.objects.filter(user=user).exists():
        reasons.append("✔ Based on products you viewed recently.")

    if OrderItem.objects.filter(order__user=user).exists():
        reasons.append("✔ Based on your previous purchases.")

    if not reasons:
        reasons.append("✔ Smart suggestions tailored for you.")

    return render(request, "recommendations.html", {
        "products": products,
        "reasons": reasons
    })
from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import product_details, ViewedProduct

@login_required
def view_product(request, product_id):
    # Get the product
    product = get_object_or_404(product_details, id=product_id)

    # Save viewed product entry for recommendations
    ViewedProduct.objects.create(
        user=request.user,
        product=product
    )

    return render(request, "view_product.html", {"product": product})



# ---------------- OUTFIT COLOR SYSTEM --------------------

import cv2
import numpy as np
from sklearn.cluster import KMeans
from .models import product_details


def extract_dominant_color(image_path, k=3):
    img = cv2.imread(image_path)
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    img = img.reshape((-1, 3))

    kmeans = KMeans(n_clusters=k)
    kmeans.fit(img)

    colors = kmeans.cluster_centers_.astype(int)
    labels = kmeans.labels_
    label_counts = np.bincount(labels)

    # Pick the most common cluster → TRUE dominant color
    dominant_color = colors[label_counts.argmax()]

    return tuple(dominant_color)


def map_color_to_style(rgb):
    r, g, b = rgb

    if r > 150 and g < 130:
        return "gold"

    if b > 120 and r < 150:
        return "silver"

    if r > 180 and g > 180 and b > 180:
        return "diamond"

    return "generic"


def recommend_ornaments(image_path):
    dominant_color = extract_dominant_color(image_path)
    style = map_color_to_style(dominant_color)

    if style == "gold":
        return product_details.objects.filter(
            category__icontains="gold"
        ).order_by("?")[:10]

    if style == "silver":
        return product_details.objects.filter(
            category__icontains="silver"
        ).order_by("?")[:10]

    if style == "diamond":
        return product_details.objects.filter(
            category__icontains="diamond"
        ).order_by("?")[:10]

    # generic fallback
    return product_details.objects.all().order_by("?")[:10]


# ---------------- UPLOAD VIEW --------------------

from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.core.files.storage import FileSystemStorage


@login_required
def outfit_upload(request):
    recommended_products = None

    if request.method == "POST" and request.FILES.get("outfit"):
        outfit_image = request.FILES["outfit"]

        fs = FileSystemStorage(location="media/outfits/")
        filename = fs.save(outfit_image.name, outfit_image)
        image_path = fs.path(filename)

        recommended_products = recommend_ornaments(image_path)

    return render(request, "outfit_recommendation.html", {
        "products": recommended_products,
    })
from django.shortcuts import render
from django.contrib.auth.models import User
from .models import product_details, Order



from django.contrib.auth.models import User
from django.contrib.auth.models import User
from django.shortcuts import render, redirect

def manage_users(request):
    users = User.objects.all()
    return render(request, "manage_users.html", {"users": users})

def delete_user(request, id):
    user = User.objects.get(id=id)
    user.delete()
    return redirect("manage_users")
from django.shortcuts import render, redirect, get_object_or_404
from .models import product_details

def manage_products(request):
    products = product_details.objects.all()
    return render(request, "manage_products.html", {"products": products})

def delete_product(request, id):
    product = get_object_or_404(product_details, id=id)
    product.delete()
    return redirect("manage_products")

# def add_product(request):
#     if request.method == "POST":
#         title = request.POST.get("title")
#         description = request.POST.get("description")
#         price = request.POST.get("price")
#         category = request.POST.get("category")
#         image = request.FILES.get("image")
        

#         product_details.objects.create(
#             title=title,
#             description=description,
#             price=price,
#             category=category,
#             image=image
            
#         )

#         return redirect("manage_products")

def add_product(request):
    if request.method == "POST":
        title = request.POST.get("title")
        description = request.POST.get("description")
        price = request.POST.get("price")
        category = request.POST.get("category")
        image = request.FILES.get("image")
        stock = request.POST.get("stock")  # Get stock from form

        product_details.objects.create(
            title=title,
            description=description,
            price=price,
            category=category,
            image=image,
            stock=stock
        )

        return redirect("manage_products")


    return render(request, "add_product.html")
def edit_product(request, id):
    product = get_object_or_404(product_details, id=id)

    if request.method == "POST":
        product.title = request.POST.get("title")
        product.description = request.POST.get("description")
        product.price = request.POST.get("price")
        product.category = request.POST.get("category")
        product.stock = request.POST.get("stock")  # Add stock here

        if request.FILES.get("image"):
            product.image = request.FILES.get("image")

        product.save()
        return redirect("manage_products")

    return render(request, "edit_product.html", {"product": product})
    
from django.contrib.auth import authenticate, login
from django.contrib import messages

def admin_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None and user.is_staff:  # Only admin/staff allowed
            login(request, user)
            return redirect("admin_dashboard")
        else:
            messages.error(request, "Invalid admin credentials!")

    return render(request, "admin_login.html")
from django.contrib.admin.views.decorators import staff_member_required

def admin_dashboard(request):
    total_users = User.objects.count()
    total_products = product_details.objects.count()
    total_orders = Order.objects.count()
    total_revenue = sum(o.total_amount or 0 for o in Order.objects.all())

    return render(request, "admin_dashboard.html", {
        "total_users": total_users,
        "total_products": total_products,
        "total_orders": total_orders,
        "total_revenue": total_revenue,
    })

# near top of views.py


# Optional simple admin-like views for creating/editing festival entries via site (protect with staff check)
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Festival, product_details

# ------------------ FESTIVAL RECOMMENDATIONS ------------------ #
@login_required  # optional: remove if accessible to all users
def festival_recommendations(request):
    festivals = Festival.objects.all()
    selected_festival = None
    recommended_products = None

    if request.method == "POST":
        festival_id = request.POST.get("festival_id")
        if festival_id:
            selected_festival = get_object_or_404(Festival, id=festival_id)
            recommended_products = selected_festival.products.all()

    return render(request, "festival_recommendations.html", {
        "festivals": festivals,
        "selected_festival": selected_festival,
        "recommended_products": recommended_products,
    })

from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json

from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from .models import ChatMessage

def chatbot_page(request):
    return render(request, "chatbot.html")

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import ChatMessage, product_details
import json

# ---------------------------
# Chatbot Page
# ---------------------------
def chatbot_page(request):
    return render(request, "chatbot.html")


# ---------------------------
# Chatbot Submit
# ---------------------------
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import render
from .models import product_details, ChatMessage
import json

from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.decorators import login_required
from .models import ChatMessage, product_details, Booking
import json

@login_required
def chatbot_page(request):
    return render(request, "chatbot.html")
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import AnonymousUser

@csrf_exempt
def chatbot_submit(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)

            message = data.get("enquiry", "").strip()
            step = data.get("step")

            # STEP 1: Show virtual try-on products
            if "virtual" in message.lower() or "try on" in message.lower():
                products = product_details.objects.filter(price__gt=3500)

                product_list = [{
                    "id": p.id,
                    "title": p.title,
                    "price": p.price,
                    "image": p.image.url if p.image else ""
                } for p in products]

                return JsonResponse({
                    "type": "virtual_products",
                    "products": product_list,
                    "message": "Here are our premium virtual try-on products ✨"
                })

            # STEP 2: Book clicked → CHECK LOGIN
            if step == "book_product":

                if not request.user.is_authenticated:
                    return JsonResponse({
                        "type": "login_required",
                        "message": "🔐 Please login to book this product."
                    })

                return JsonResponse({
                    "type": "get_name",
                    "message": "Great choice 😊 Please enter your name."
                })

            # STEP 3: Name
            if step == "get_name":
                request.session["chat_name"] = message
                return JsonResponse({
                    "type": "get_email",
                    "message": "Please enter your email address 📧"
                })

            # STEP 4: Email
            if step == "get_email":
                request.session["chat_email"] = message
                return JsonResponse({
                    "type": "get_phone",
                    "message": "Please enter your phone number 📞"
                })

            # STEP 5: Phone → Save booking
            if step == "get_phone":

                ChatMessage.objects.create(
                    user=request.user,
                    enquiry="Virtual Try-On Booking",
                    name=request.session.get("chat_name"),
                    email=request.session.get("chat_email"),
                    phone=message,
                    bot_reply="Delivery agent will contact you soon"
                )

                return JsonResponse({
                    "type": "done",
                    "message": "✅ Thank you! Our delivery agent will contact you soon."
                })

            return JsonResponse({
                "type": "message",
                "message": "Type *show virtual try on* to begin ✨"
            })

        except Exception as e:
            print("CHATBOT ERROR:", e)
            return JsonResponse({"error": "Something went wrong"}, status=500)


@login_required
def book_product(request, product_id):
    if request.method == "POST":
        product = get_object_or_404(product_details, id=product_id, virtual_try_on=True, price__gt=3500)
        Booking.objects.create(user=request.user, product=product)
        return JsonResponse({"status": "success", "message": f"You have booked {product.title}!"})
    return JsonResponse({"error": "Invalid request"}, status=405)


from django.contrib.auth import logout
from django.shortcuts import redirect

def logout_view(request):
    logout(request)  # Logs out the user
    return redirect('/')  # Redirect to home page after logout
