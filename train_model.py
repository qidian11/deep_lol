import os
from multiprocessing import freeze_support

import torch
from torchvision import transforms

from my_dataset import MyDataSet
from utils import read_split_data, plot_data_loader_image
from head_cnn import head_model
from tb_model import tb_model
from w_cnn import w_model

import matplotlib.pyplot as plt

# http://download.tensorflow.org/example_images/flower_photos.tgz
head_root = "./head/"  # 数据集所在根目录
head_json_path = 'head.json'
head_pth_path = 'head_cnn.pth'

tb_root = "./game/"
tb_json_path = 'tb.json'
tb_pth_path = 'tb_cnn.pth'

w_root = './w/'
w_json_path = 'w.json'
w_pth_path = 'w_cnn.pth'


root = w_root
model = w_model
pth_path = w_pth_path
json_path = w_json_path


def train():
    # device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    # print("using {} device.".format(device))

    train_images_path, train_images_label, val_images_path, val_images_label = read_split_data(root,json_path)

    data_transform = {
        "train": transforms.Compose([# transforms.RandomResizedCrop(224),
                                     # transforms.RandomHorizontalFlip(),
                                     transforms.ToTensor(),
                                     transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])]),
        "val": transforms.Compose([# transforms.Resize(256),
                                   # transforms.CenterCrop(224),
                                   transforms.ToTensor(),
                                   transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])])}

    train_data_set = MyDataSet(images_path=train_images_path,
                               images_class=train_images_label,
                               transform=data_transform["train"])

    val_data_set = MyDataSet(images_path=val_images_path,
                               images_class=val_images_label,
                               transform=data_transform["val"])

    batch_size = 8
    nw = min([os.cpu_count(), batch_size if batch_size > 1 else 0, 8])  # number of workers
    print('Using {} dataloader workers'.format(nw))
    train_loader = torch.utils.data.DataLoader(train_data_set,
                                               batch_size=batch_size,
                                               shuffle=True,
                                               num_workers=nw,
                                               collate_fn=train_data_set.collate_fn)
    val_loader = torch.utils.data.DataLoader(train_data_set,
                                               batch_size=batch_size,
                                               shuffle=False,
                                               num_workers=nw,
                                               collate_fn=val_data_set.collate_fn)

    # plot_data_loader_image(train_loader)
    loss_func = torch.nn.CrossEntropyLoss()
    opt = torch.optim.Adam(model.parameters(), lr=0.001)
    loss_count = []
    for step, data in enumerate(train_loader):
        images, labels = data
        print('labels:',labels)
        # print(images.shape)  # torch.Size([8, 3, 266, 263])
        out = model(images)  # torch.Size([128,10])
        print('out:',out)
        loss = loss_func(out, labels)
        print('loss:',loss)
        # 使用优化器优化损失
        opt.zero_grad()  # 清空上一步残余更新参数值
        loss.backward()  # 误差反向传播，计算参数更新值
        opt.step()  # 将参数更新值施加到net的parmeters上
        if step % 20 == 0:
            loss_count.append(loss)
            print('{}:\t'.format(step), loss.item())
            torch.save(model.state_dict(), pth_path)
        if step % 100 == 0:
            for a, b in val_loader:
                # print(a)
                # print(b)
                test_x = a
                test_y = b
                out = model(test_x)
                # print('test_out:\t',torch.max(out,1)[1])
                # print('test_y:\t',test_y)
                accuracy = torch.max(out, 1)[1].numpy() == test_y.numpy()
                # print(accuracy)
                print('accuracy:\t', accuracy.mean())
                break
    torch.save(model.state_dict(), pth_path)
    new_loss_count = []
    for loss in loss_count:
        new_loss_count.append(loss.detach().numpy())
    print(new_loss_count)
    plt.figure('PyTorch_CNN_Loss')
    plt.plot(new_loss_count, label='Loss')
    plt.legend()
    plt.show()

if __name__ == '__main__':
    freeze_support()
    train()
