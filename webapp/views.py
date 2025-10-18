from django.shortcuts import render

from .models import predict
from django.shortcuts import render
import numpy as np

class_names = ['Normal',' Hemorrhagic']
# Create your views here.
def home(request):
	return render(request,'index.html')
def input(request):
	return render(request,'input.html')
def output(request):
	img=request.FILES['file']
	algo=request.POST.get('algo')
	out=predict(img,algo)
	print(out)
	out=np.argmax(out)
	print(out)
	#classes = class_names[int(out)]
	classes = class_names[out]

	print(classes)
	return render(request,'output.html',{'out':classes})
