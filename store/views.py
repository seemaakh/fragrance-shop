from django.shortcuts import render,redirect
from .models import Product,Category, Profile
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .forms import SignUpForm, UpdateUserForm, ChangePasswordForm, UserInfoForm
from django import forms
from django.db.models import Q
import json
from cart.cart import Cart
from payment.forms import ShippingForm
from payment.models import ShippingAddress
from collections import defaultdict

from .models import QuizQuestion

# from .models import Question, Perfume

# Create your views here.
def product(request,pk):
	product = Product.objects.get(id=pk)
	return render(request, 'product.html', {'product':product})

def category_summary(request):
	categories = Category.objects.all()
	return render(request, 'category_summary.html', {"categories":categories})	


def category(request,foo):
	# Replace Hyphens with Spaces
	foo = foo.replace('-', ' ')
	# Grab the category from the url
	try:
		# Look Up The Category
		category = Category.objects.get(name=foo)
		products = Product.objects.filter(category=category)
		return render(request, 'category.html', {'products':products, 'category':category})
	except:
		messages.success(request, ("That Category Doesn't Exist."))
		return redirect('home')

def home(request):
    # Fetch only the first 4 products for the "All Products" section
    products = Product.objects.all()[:4]

    # Fetch best-selling products
    best_selling_products = Product.objects.filter(is_best_selling=True)

    return render(request, 'home.html', {
        'products': products,  # Limited to 4 products
        'best_selling_products': best_selling_products
    })

def about(request):
	return render(request, 'about.html', {})



def login_user(request):
	if request.method == "POST":
		username = request.POST['username']
		password = request.POST['password']
		user = authenticate(request, username=username, password=password)
		if user is not None:
			login(request, user)

			# Do some shopping cart stuff
			current_user = Profile.objects.get(user__id=request.user.id)
			# Get their saved cart from database
			saved_cart = current_user.old_cart
			# Convert database string to python dictionary
			if saved_cart:
				# Convert to dictionary using JSON
				converted_cart = json.loads(saved_cart)
				# Add the loaded cart dictionary to our session
				# Get the cart
				cart = Cart(request)
				# Loop thru the cart and add the items from the database
				for key,value in converted_cart.items():
					cart.db_add(product=key, quantity=value)

			messages.success(request, ("You Have Been Logged In!"))
			return redirect('home')
		else:
			messages.success(request, ("There was an error, please try again..."))
			return redirect('login')

	else:
		return render(request, 'login.html', {})

	
def logout_user(request):
	logout(request)
	messages.success(request, ("You have been logged out."))
	return redirect('home')

def register_user(request):
    form = SignUpForm()
    if request.method == "POST":
        # Logout any existing user
        logout(request)
        
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()  # Save user instance to the database
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password1')
            
            # Authenticate and log in the user
            user = authenticate(username=username, password=password)
            if user:
                login(request, user)
                messages.success(request, "Account created successfully!")
                return redirect('home')
            else:
                messages.error(request, "Authentication failed. Please try logging in.")
                return redirect('login')  # Optionally redirect to login
        else:
            print(form.errors)  # Debugging
            messages.error(request, f"Registration failed: {form.errors.as_text()}")
            return redirect('register')
    return render(request, 'register.html', {'form': form})
	
def update_user(request):
	if request.user.is_authenticated:
		current_user = User.objects.get(id=request.user.id)
		user_form = UpdateUserForm(request.POST or None, instance=current_user)

		if user_form.is_valid():
			user_form.save()

			login(request, current_user)
			messages.success(request, "User Has Been Updated!!")
			return redirect('home')
		return render(request, "update_user.html", {'user_form':user_form})
	else:
		messages.success(request, "You Must Be Logged In To Access That Page!!")
		return redirect('home')
	
def update_password(request):
	if request.user.is_authenticated:
		current_user = request.user
		# Did they fill out the form
		if request.method  == 'POST':
			form = ChangePasswordForm(current_user, request.POST)
			# Is the form valid
			if form.is_valid():
				form.save()
				messages.success(request, "Your Password Has Been Updated.")
				login(request, current_user)
				return redirect('update_user')
			else:
				for error in list(form.errors.values()):
					messages.error(request, error)
					return redirect('update_password')
		else:
			form = ChangePasswordForm(current_user)
			return render(request, "update_password.html", {'form':form})
	else:
		messages.success(request, "You Must Be Logged In To View That Page")
		return redirect('home')
	
# def update_info(request):
#     if request.user.is_authenticated:
#         # Get Current User
#         current_user = Profile.objects.get(user__id=request.user.id)
#         # Get or create ShippingAddress for the user
#         shipping_user, created = ShippingAddress.objects.get_or_create(user_id=request.user.id)

#         # Get original User Form
#         form = UserInfoForm(request.POST or None, instance=current_user)
#         shipping_form = ShippingForm(request.POST or None, instance=shipping_user)

#         if request.method == 'POST' and form.is_valid() and shipping_form.is_valid():
#             # Save both forms
#             form.save()
#             shipping_form.save()
#             messages.success(request, "Your Info Has Been Updated!!")
#             return redirect('home')  # Redirect only after saving successfully
        
#         # Render the form for GET requests or invalid POST submissions
#         return render(request, "update_info.html", {'form': form, 'shipping_form': shipping_form})
#     else:
#         messages.warning(request, "You Must Be Logged In To Access That Page!!")
#         return redirect('home')
def update_info(request):
	if request.user.is_authenticated:
		# Get Current User
		current_user = Profile.objects.get(user__id=request.user.id)
		# Get Current User's Shipping Info
		shipping_user = ShippingAddress.objects.get(user__id=request.user.id)
		
		# Get original User Form
		form = UserInfoForm(request.POST or None, instance=current_user)
		# Get User's Shipping Form
		shipping_form = ShippingForm(request.POST or None, instance=shipping_user)		
		if form.is_valid() or shipping_form.is_valid():
			# Save original form
			form.save()
			# Save shipping form
			shipping_form.save()

			messages.success(request, "Your Info Has Been Updated!!")
			return redirect('home')
		return render(request, "update_info.html", {'form':form, 'shipping_form':shipping_form})
	else:
		messages.success(request, "You Must Be Logged In To Access That Page!!")
		return redirect('home')

	
def search(request):
	# Determine if they filled out the form
	if request.method == "POST":
		searched = request.POST['searched']
		# Query The Products DB Model
		searched = Product.objects.filter(Q(name__icontains=searched) | Q(description__icontains=searched))
		# Test for null
		if not searched:
			messages.success(request, "That Product Does Not Exist...Please try Again.")
			return render(request, "search.html", {})
		else:
			return render(request, "search.html", {'searched':searched})
	else:
		return render(request, "search.html", {})	
	
def contact(request):
	return render(request,'contact.html',{})


# from django.shortcuts import render
# from .models import Question, Perfume

# def quiz(request):
#     if request.method == 'POST':
#         selected_answers = {}
#         for key, value in request.POST.items():
#             if key.startswith('question_'):
#                 selected_answers[key] = value

#         if selected_answers:
#             # Find the most common scent category based on selected answers
#             recommended_category = max(set(selected_answers.values()), key=selected_answers.values().count)
#             perfumes = Perfume.objects.filter(scent_category=recommended_category)
#             return render(request, 'quiz_results.html', {'perfumes': perfumes})
#         else:
#             return render(request, 'quiz_results.html', {'error': 'Please answer all questions.'})

#     else:
#         questions = Question.objects.prefetch_related('answer_set')
#         return render(request, 'quiz.html', {'questions': questions})





def quiz_view(request):
    questions = QuizQuestion.objects.all()
    if request.method == "POST":
        # Collect answers from the user
        answers = [request.POST.get(f"question_{q.id}") for q in questions]

        # Initialize a dictionary to store product scores
        product_scores = defaultdict(int)

        # Filter products and calculate scores
        products = Product.objects.all()
        for product in products:
            for answer in answers:
                if answer and answer.lower() in product.description.lower():
                    product_scores[product] += 1

        # Sort products by score in descending order
        sorted_products = sorted(product_scores.items(), key=lambda x: x[1], reverse=True)

        # Get top 2 products
        recommendations = [product for product, score in sorted_products[:2]]

        return render(request, "quiz_results.html", {"recommendations": recommendations})

    return render(request, "quiz.html", {"questions": questions})

