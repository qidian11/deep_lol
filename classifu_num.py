import numpy as np
from PIL import Image
import os
import random
import shutil


def classify(image_files):
    image_list = os.listdir(image_files)
    np_array = np.empty((len(image_list),77))
    for i in range(len(image_list)):
        # print(np_array[i])
        image = image_list[i]
        image_path = image_files + '/' + image
        img = np.array(Image.open(image_path))
        img = img[::2,::2]
        # print(img)
        img = img.reshape(img.shape[0]*img.shape[1],)
        if img.shape[0] != 77:
            print(img)
            img = np.pad(img, (0, 77-img.shape[0]), 'constant')
            print(img)
        np_array[i] = img
        print(img.shape)


    return np_array


img_file = 'pics/ingame/money/num'
# np_array = classify(img_file)
# np.save('np_array', np_array)
np_array = np.load('np_array.npy')
uniques = np.unique(np_array,axis=0)
print(np_array.shape)
print(uniques.shape)
index_list = []

for i in uniques:
    print(np.where(np.all(i == np_array, axis=1))[0].shape)
    print(type(np.where(np.all(i == np_array, axis=1)[0])))
    index_list.append(np.where(np.all(i == np_array, axis=1))[0])


dir_list = os.listdir(img_file)
img_list = []
for file in dir_list:
    if 'png' in file:
        img_list.append(file)
t = 0
for i in index_list:
    t_path = 'pics/ingame/money/num/' + str(t)
    if not os.path.exists(t_path):
        os.mkdir(t_path)
    for j in i:
        img = img_list[j]
        img_path = img_file + '/' + img
        target_path = t_path + '/' + img
        print(img_path)
        print(target_path)
        shutil.copyfile(img_path,target_path)
    t += 1
