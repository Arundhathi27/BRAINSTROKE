from django.db import models
#from keras.models import load_model
#import cv2
import numpy as np
import pickle
from tensorflow.keras.preprocessing import image
import tensorflow as tf
import json
from PIL import Image


#from keras.models import load_model
from tensorflow.keras.models import load_model
# Load models only when needed to avoid startup delays
# cnn = load_model(r"C:\Users\arund\Music\Backend project\Backend project\CODE\front end\CNN_new.h5")
# vgg16 = load_model(r"C:\Users\arund\Music\Backend project\Backend project\CODE\front end\VGG16_new.h5")

def predict(img,algo):
	file = Image.open(img)
	img = file.resize((48,48))
	img_array = np.asarray(img).astype(np.uint8)
	#res = cv2.resize(img,(224,224), interpolation = cv2.INTER_CUBIC)
	res = img_array.reshape([-1,48, 48,3])
	print(res.shape)
	if algo=='cnn':
		cnn = load_model(r"C:\Users\arund\Music\Backend project\Backend project\CODE\front end\CNN_new.h5")
		y_pred=cnn.predict(res)
		return y_pred[0]
	else:
		vgg16 = load_model(r"C:\Users\arund\Music\Backend project\Backend project\CODE\front end\VGG16_new.h5")
		y_pred=vgg16.predict(res)
		return y_pred[0]

