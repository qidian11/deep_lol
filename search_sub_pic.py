import aircv as ac
from PIL import Image
import os


def matchImg(imgsrc, imgobj, confidence=0.8):# imgsrc=原始图像，imgobj=待查找的图片
    # 查找hero confidence 设置为0.35
    # 其他设置为0.8
    imsrc = ac.imread(imgsrc)
    imobj = ac.imread(imgobj)

    match_result = ac.find_template(imsrc, imobj, confidence)
    # {'confidence': 0.5435812473297119, 'rectangle': ((394, 384), (394, 416), (450, 384), (450, 416)), 'result': (422.0, 400.0)}
    # if match_result is not None:
    #     match_result['shape'] = (imsrc.shape[1], imsrc.shape[0])  # 0为高，1为宽

    return match_result


def get_box(pos):
    box = (pos[0][0],pos[0][1],pos[3][0],pos[3][1])
    return box


def crop(src_path,new_path,box,):
    # if not os.path.exists(new_path):
    #     os.mkdir(new_path)
    # temp_list = os.listdir(file_path)
    # pic_list = []
    # for i in temp_list:
    #     if 'png' in i:
    #         pic_list.append(i)
    # for index in range(len(pic_list)):
    img = Image.open(src_path)
    print(img.format, img.size, img.mode)
    # img.show()
    # box1 = (17, 16, 158, 189)  # 设置左、上、右、下的像素
    image1 = img.crop(box)  # 图像裁剪
    image1.save(new_path)

# imgsrc = "28.png"
# imgobj = "111.png"
# print('in search '*3)
# match_result = matchImg(imgsrc, imgobj,confidence=0.24)
# print(match_result)

# w_pos = [(789, 937), (789, 1022), (857, 937), (857, 1022)] # 左上，左下，右上，右下
# head_pos = [(528, 939), (528, 1063), (672, 939), (672, 1063)]
# money_pos = [(1199, 1044), (1199, 1066), (1285, 1044), (1285, 1066)]
# map_pos = [(1648, 808), (1648, 1074), (1911, 808), (1911, 1074)]
#
#
# hero1_pos = [(1665, 730), (1665, 775), (1715, 730), (1715, 775)]
# hero2_pos = [(1730, 730), (1730, 775), (1780, 730), (1780, 775)]
# hero3_pos = [(1800, 730), (1800, 775), (1850, 730), (1850, 775)]
# hero4_pos = [(1860, 730), (1860, 775), (1910, 730), (1910, 775)]




# box = get_box(hero1_pos)
# file_path = 'test_hero'
# new_path = 'test_hero/hero'
# crop(file_path, new_path, box)
