from django.shortcuts import render, redirect
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from .models import predict, User
from django.shortcuts import render
import numpy as np
from django.contrib import messages

class_names = ['Normal', 'Hemorrhagic']
# Create your views here.
def home(request):
	return render(request,'index.html')
@csrf_exempt
def register(request):
	if request.method == 'POST':
		full_name = request.POST.get('full_name')
		email = request.POST.get('email')
		password = request.POST.get('password')
		confirm_password = request.POST.get('confirm_password')
		
		# Validation
		if not all([full_name, email, password, confirm_password]):
			return render(request, 'register.html', {'error': 'All fields are required'})
		
		if password != confirm_password:
			return render(request, 'register.html', {'error': 'Passwords do not match'})
		
		if len(password) < 6:
			return render(request, 'register.html', {'error': 'Password must be at least 6 characters'})
		
		# Check if user already exists
		if User.objects.filter(email=email).exists():
			return render(request, 'register.html', {'error': 'Email already registered'})
		
		try:
			# Create new user
			user = User(full_name=full_name, email=email)
			user.set_password(password)
			user.save()
			
			return render(request, 'register.html', {'success': 'Registration successful! You can now login.'})
		except Exception as e:
			return render(request, 'register.html', {'error': f'Registration failed: {str(e)}'})
	
	return render(request, 'register.html')

@csrf_exempt
def input(request):
	if request.method == 'POST':
		# Handle login form submission
		email = request.POST.get('email')
		password = request.POST.get('pass')
		
		# Authenticate user
		if email and password:
			try:
				user = User.objects.get(email=email)
				if user.check_password(password):
					# Store user info in session
					request.session['user_id'] = user.id
					request.session['user_email'] = user.email
					request.session['user_name'] = user.full_name
					return render(request, 'input.html', {'user': user})
				else:
					return render(request, 'index.html', {'error': 'Invalid email or password'})
			except User.DoesNotExist:
				return render(request, 'index.html', {'error': 'Invalid email or password'})
		else:
			return render(request, 'index.html', {'error': 'Please enter valid credentials'})
	
	# Check if user is logged in
	if 'user_id' in request.session:
		return render(request,'input.html')
	else:
		return redirect('home')
@csrf_exempt
def output(request):
	try:
		if request.method == 'POST':
			if 'file' not in request.FILES:
				return render(request, 'input.html', {'error': 'Please select an image file'})
			
			img = request.FILES['file']
			algo = request.POST.get('algo')
			
			if not algo:
				return render(request, 'input.html', {'error': 'Please select an algorithm'})
			
			print(f"Processing image: {img.name} with algorithm: {algo}")
			
			# Call prediction function
			out = predict(img, algo)
			print(f"Prediction output: {out}")
			
			# Get the class with highest probability
			out_index = np.argmax(out)
			print(f"Predicted class index: {out_index}")
			
			# Get class name
			classes = class_names[out_index]
			confidence = float(out[out_index]) * 100
			
			print(f"Predicted class: {classes} with confidence: {confidence:.2f}%")
			
			return render(request, 'output.html', {
				'prediction': classes,
				'confidence': f"{confidence:.2f}%",
				'algorithm': algo.upper()
			})
		else:
			return render(request, 'input.html')
			
	except Exception as e:
		print(f"Error in output view: {str(e)}")
		return render(request, 'input.html', {'error': f'Error processing image: {str(e)}'})
