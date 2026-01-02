import cv2
import numpy as np
import os
from PIL import Image

def pic_2_binary(src_path,target_path):
    print(src_path)
    img = cv2.imread(src_path,cv2.IMREAD_UNCHANGED)
    #彩色图像转为灰度图像
    gray = cv2.cvtColor(img,cv2.COLOR_RGB2GRAY)
    ret, binary = cv2.threshold(gray, 180, 255, cv2.THRESH_BINARY)
    # print("threshold value %s" % ret)
    cv2.imwrite(target_path, binary)
    return binary


# 获取亮度为255的列
def getV(image):
    vProjection = np.zeros(image.shape,np.uint8);
    #图像高与宽
    (h,w) = image.shape
    #长度与图像宽度一致的数组
    w_ = [0]*w
    #循环统计每一列白色像素的个数
    for x in range(w):
        for y in range(h):
            if image[y,x] == 255:
                w_[x]+=1
    #绘制垂直平投影图像
    for x in range(w):
        for y in range(h-w_[x],h):
            vProjection[y,x] = 255
    return w_

def get_pos(w_,h):
    mark0 = 0
    pos_list = []
    for i in range(len(w_)):
        if w_[i] > 0 and mark0 == 0:
            w_start = i
            mark0 = 1
        if w_[i] == 0 and mark0 == 1:
            w_end = i
            mark0 = 0
            pos_list.append((w_start,0,w_end,h))
    return pos_list

def crop_img(img_path,box,index1,index2):
    img = Image.open(img_path)
    # img.show()
    # box1 = (17, 16, 158, 189)  # 设置左、上、右、下的像素
    image1 = img.crop(box)  # 图像裁剪
    image1.save(num_path + '\\' + str(index1)+'_'+str(index2) + '.png')


file_path = 'pics/ingame/money'
num_path = 'pics/ingame/money/num'
if not os.path.exists(num_path):
    os.mkdir(num_path)
binary_path = file_path + '//binary'
if not os.path.exists(binary_path):
    os.mkdir(binary_path)
money_list = os.listdir(file_path)
for j in range(len(money_list)):
    money = money_list[j]
    if 'png' in money:
        src_path = file_path + '//' + money
        target_path = file_path + '//binary//' + money
        img = pic_2_binary(src_path,target_path)
        h = img.shape[0]
        w_list = getV(img)
        pos_list = get_pos(w_list,h)
        print(pos_list)
        for i in range(len(pos_list)):
            crop_img(target_path,pos_list[i],j,i)