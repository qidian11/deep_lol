from torchvision import transforms
from head_cnn import head_model
from PIL import Image
import torch
import os


head_pth_path = 'head_cnn.pth'
data_transform = transforms.Compose([# transforms.RandomResizedCrop(224),
                                     # transforms.RandomHorizontalFlip(),
                                     transforms.ToTensor(),
                                     transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])])

head_model.load_state_dict(torch.load(head_pth_path))
head_model.eval()


def pred_alive(model, img):
    # 将输入的图像从array格式转为image
    img = Image.open(img)
    # 自己定义的pytorch transform方法
    img = data_transform(img)
    img = torch.unsqueeze(img, dim=0)
    # .view()用来增加一个维度
    # 我的图像的shape为(1, 64, 64)
    # channel为1，H为64， W为64
    # 因为训练的时候输入的照片的维度为(batch_size, channel, H, W) 所以需要再新增一个维度
    # 增加的维度是batch size，这里输入的一张图片，所以为1
    output = model(img)
    _, prediction = torch.max(output, 1)
    # 将预测结果从tensor转为array，并抽取结果
    prediction = prediction.numpy()[0]
    return prediction


# src_path = 'test_head/head/'
# head_list = os.listdir(src_path)
# for head in head_list:
#
#     img = src_path + head
#     print(img)
#     prediction = pred_alive(head_model, img)
#     print(prediction)


