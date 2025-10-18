from django.db import models
from django.contrib.auth.hashers import make_password, check_password
#from keras.models import load_model
#import cv2
import numpy as np
import pickle
from tensorflow.keras.preprocessing import image
import tensorflow as tf
import json
from PIL import Image

# User model for registration and authentication
class User(models.Model):
	full_name = models.CharField(max_length=100)
	email = models.EmailField(unique=True)
	password = models.CharField(max_length=128)
	created_at = models.DateTimeField(auto_now_add=True)
	
	def __str__(self):
		return self.email
	
	def set_password(self, raw_password):
		self.password = make_password(raw_password)
	
	def check_password(self, raw_password):
		return check_password(raw_password, self.password)


#from keras.models import load_model
from tensorflow.keras.models import load_model
# Load models only when needed to avoid startup delays
# cnn = load_model(r"C:\Users\arund\Music\Backend project\Backend project\CODE\front end\CNN_new.h5")
# vgg16 = load_model(r"C:\Users\arund\Music\Backend project\Backend project\CODE\front end\VGG16_new.h5")

def predict(img,algo):
	import os
	from django.conf import settings
	
	try:
		file = Image.open(img)
		img = file.resize((48,48))
		img_array = np.asarray(img).astype(np.uint8)
		res = img_array.reshape([-1,48, 48,3])
		print(f"Image shape: {res.shape}")
		
		# Use relative paths from the project root
		base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
		
		if algo=='cnn':
			model_path = os.path.join(base_dir, 'CNN_new.h5')
			print(f"Loading CNN model from: {model_path}")
			cnn = load_model(model_path)
			y_pred = cnn.predict(res)
			return y_pred[0]
		else:
			model_path = os.path.join(base_dir, 'VGG16_new.h5')
			print(f"Loading VGG16 model from: {model_path}")
			vgg16 = load_model(model_path)
			y_pred = vgg16.predict(res)
			return y_pred[0]
			
	except Exception as e:
		print(f"Error in predict function: {str(e)}")
		raise e

