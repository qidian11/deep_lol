import os
import shutil
from hashlib import md5


def getFileMD5(filePath):
    with open(filePath, "rb") as fp:
        md5obj = md5()
        md5obj.update(fp.read())
        file_md5 = md5obj.hexdigest()
        return file_md5


def check_repeat(data_dir, label, backup_dir, between_class, delete, backup, files_md5):
    count_repeat = 0  # 重复图片数量
    label_dir = os.path.join(data_dir, label)  # label 文件夹目录

    if not between_class:  # 如果不统计类间重复图片统计
        files_md5 = []  # 则每次新的类别需要清空MD5的列表

    for parent, dirs, files in os.walk(label_dir):  # 遍历 label 文件夹

        if files == []:  # 跳过无文件的文件夹
            continue

        for file in files:  # 遍历当前 parent 下的文件
            cur_file = os.path.join(parent, file)  # 当前遍历的文件路径
            md5 = getFileMD5(cur_file)  # 获取当前文件的MD5值
            if md5 in files_md5:  # MD5值在MD5列表中，则当前文件重复
                print('*'*20)
                count_repeat += 1  # 更新重复图片数量

                if backup:  # 备份文件
                    cur_backup_dir = parent.replace(data_dir, backup_dir)
                    if not os.path.exists(cur_backup_dir):
                        os.makedirs(cur_backup_dir)
                    dst_file = os.path.join(cur_backup_dir, file)  # 备份文件路径
                    shutil.copy(cur_file, dst_file)  # 文件备份

                if delete:  # 文件删除
                    os.remove(cur_file)
            else:  # MD5值不在MD5列表中，更新MD5列表
                files_md5.append(md5)
    return count_repeat


def count_images(data_dir, backup_dir, between_class=False, delete=False, backup=True):
    labels = []  # data_dir 下19类数据的文件夹名
    for dir in os.listdir(data_dir):  # os.listdir返回文件夹和文件，只筛选 data_dir 下的文件夹
        cur_dir = os.path.join(data_dir, dir)
        if os.path.isdir(cur_dir):
            labels.append(dir)

    files_md5 = []  # 存放文件的MD5，重复的图片MD5值相同

    # 遍历 19 类数据的文件夹
    print("文件夹\t重复图片数量")
    for label in labels:
        count_repeat = check_repeat(data_dir, label, backup_dir, between_class, delete, backup, files_md5)
        print("{}\t{}".format(label, count_repeat))


def dedup():
    delete = True  # 是否删除重复图片
    backup = True  # 是否备份重复图片
    between_class = False  # 是否检测类间重复图片，设置为 False 只检测类内重复图片
    data_dir = 'game/'  # 待检测的数据集目录
    backup_dir = r'D:/data/备份/类内重复图片'  # 备份路径
    count_images(data_dir, backup_dir, between_class, delete, backup)  # 统计重复图片数量



dedup()
