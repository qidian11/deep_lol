from PIL import Image
import os
from time import sleep
import time
import pyautogui
import torch
from torchvision import transforms

from search_sub_pic import crop,get_box,matchImg
from screenshot import screenshot
from keyboard_mouse import move_click,press_key

from pred_tb import pred_tb
from tb_model import tb_model

from pred_alive import pred_alive
from head_cnn import head_model

from pred_w import pred_w
from w_cnn import w_model
w_pth_path = 'w_cnn.pth'

# p

w_pos = [(789, 937), (789, 1022), (857, 937), (857, 1022)] # 左上，左下，右上，右下
w_center = (823,979)
head_pos = [(528, 939), (528, 1063), (672, 939), (672, 1063)]
money_pos = [(1199, 1044), (1199, 1066), (1285, 1044), (1285, 1066)]
map_pos = [(1648, 808), (1648, 1074), (1911, 808), (1911, 1074)]

in_game_pos_list = [head_pos,w_pos,map_pos]

hero1_pos = [(1665, 730), (1665, 775), (1715, 730), (1715, 775)]
hero2_pos = [(1730, 730), (1730, 775), (1780, 730), (1780, 775)]
hero3_pos = [(1800, 730), (1800, 775), (1850, 730), (1850, 775)]
hero4_pos = [(1860, 730), (1860, 775), (1910, 730), (1910, 775)]
hero_pos_list = [hero1_pos,hero2_pos,hero3_pos,hero4_pos]
hero_state_pic_list = ['head.png','w.png','map.png']

window_path = './img/window/window.png'
map_path = './img/map/map.png'
sub_pic_file = './sub_pic/'
hero_path = './img/hero/'
my_hero_state_path = './img/myhero/'
head_path = './img/myhero/head.png'
w_path = './img/myhero/w.png'
in_game_map_path = './img/myhero/map.png'
in_home_path = './sub_pic/home.png'
shop_list = ['shoes.png','shop_1.png','shop_2.png']

def deal_img(img_path,mode): # 0 : state
    if mode == 0:
        box = get_box(map_pos)
        crop(img_path, map_path, box)
        return map_path
    elif mode == 1:
        # 截取hero头像
        hero_pic_list = []
        for i in range(len(hero_pos_list)):
            hero_pos = hero_pos_list[i]
            box = get_box(hero_pos)
            hero_pic = hero_path + str(i) + '.png'
            crop(img_path, hero_pic, box)
            hero_pic_list.append(hero_pic)
    elif mode == 2:
        # 截取 head map w
        for i in range(len(in_game_pos_list)):
            pic = my_hero_state_path + hero_state_pic_list[i]
            pos = in_game_pos_list[i]
            box = get_box(pos)
            crop(img_path, pic, box)


    pass


def get_tb_state():
    screenshot(window_path)
    map_path = deal_img(window_path, 0)
    tb_state = pred_tb(tb_model, map_path)  # 0:in 1:loading 2:out
    return tb_state


def get_alive():
    alive_state = pred_alive(head_model,head_path)
    return alive_state


def get_partner_pos():
    hero_map_pos_list = [0,0,0,0]
    for i in range(4):
        print(i)
        hero_pic_path = hero_path + str(i) + '.png'
        in_map_path = my_hero_state_path + 'map.png'
        result = matchImg(in_map_path,hero_pic_path,confidence=0.4)
        if result:
            print(result['result'])
            hero_map_pos_list[i] = result['result']
    hero_dist_list = [-700,-700,-700,-700]
    for j in range(len(hero_map_pos_list)):
        print(j)
        pos = hero_map_pos_list[j]
        if pos:
            dist = (pos[0]-13)*(pos[0]-13) + (pos[1]-250)*(pos[1]-250)
            print('dist:',dist)
            hero_dist_list[j] = dist
    print(hero_dist_list)
    index = 0
    max = -700
    for d in range(len(hero_dist_list)):
        dist = hero_dist_list[d]
        if dist > max:
            max = dist
            index = d
    return index



def out_search_loop(tb_state):
    # 忽略错误
    pyautogui.FAILSAFE = False
    last_time = time.time()
    sub_pic_list = ['play.png', 'pve.png', 'in_queue.png',
                    'confirm.png', 'search_game.png', 'accept.png',
                    'choose_hero.png', 'sup.png', 'yomi.png', 'lock.png',
                    'again.png', 'no_wait.png', 'go_on.png', 'continue.png','confirm_levle_up.png','ok.png', 'lol.png']

    lol_mark = 0
    yomi_mark = 0
    # 循环次数
    loop_count = 0
    while True:
        for sub_pic in sub_pic_list:
            print(sub_pic)
            # 初始化标记
            if sub_pic == 'play.png':
                lol_mark = 0
                yomi_mark = 0
            # 如果没有选择英雄 就不锁定
            if sub_pic == 'lock.png' and yomi_mark == 0:
                continue
            pic_path = sub_pic_file + sub_pic
            result = matchImg(window_path, pic_path)
            if result:
                loop_count = 0
                if sub_pic == 'lol.png':
                    if lol_mark == 0:
                        center = result['result']
                        print(center)
                        move_click(center)
                else:
                    center = result['result']
                    move_click(center)
                if sub_pic == 'sup.png':
                    sleep(1)
                    screenshot(window_path)
                if sub_pic == 'yomi.png':
                    yomi_mark = 1
                    break
                lol_mark = 1
            else:
                loop_count += 1
            # sleep(0.5)

        # 选中英雄后退出
        if yomi_mark:
            break

        new_time = time.time()
        if new_time - last_time > 3:
            tb_state = get_tb_state()
            last_time = new_time
            if tb_state != 2:
                break

        if loop_count >= 2:
            loop_count = 0
            pyautogui.moveRel(200, 200, )
        sleep(2)

    pic_path = sub_pic_file + 'lock.png'
    result = matchImg(window_path, pic_path)
    print(result)
    if result:
        print('lock '*3)
        center = get_center(result['rectangle'])
        move_click(center)

    return tb_state


def in_game_loop(tb_state):
    last_time = time.time()
    w_last_time = time.time()
    deal_img(window_path,1)
    while True:
        deal_img(window_path, 2)
        win_lose = matchImg(window_path,'./sub_pic/continue_game.png')
        if win_lose:
            move_click(win_lose['result'])
        alive_state = get_alive()
        if alive_state == 0: # alive
            in_home = matchImg(window_path,'./sub_pic/home0.png') or matchImg(window_path,'./sub_pic/home1.png') or matchImg(window_path,'./sub_pic/home2.png')
            if in_home:
                press_key(0x50)
                screenshot(window_path)
                sleep(0.5)
                for shop in shop_list:
                    shop_path = sub_pic_file + shop
                    result = matchImg(window_path,shop_path,0.5)
                    if result:
                        move_click(result['result'],False)
                press_key(0x50)
            level_up = matchImg(window_path,'./sub_pic/level_up.png')
            if level_up:
                move_click(level_up['result'])
            w_state = pred_w(w_model,w_path)
            if w_state == 0:
                partner_num = get_partner_pos()
                partner_pos = hero_pos_list[partner_num]
                partner_center = get_center(partner_pos)
                move_click(w_center)
                move_click(partner_center)
                sleep(15)
            else:
                if in_home:
                    # 如果w激活并且在泉水，就再按一次w
                    move_click((1800, 200))
                    press_key(0x57) # 按下w
                w_new_time = time.time()
                if w_new_time - w_last_time > 12:
                    press_key(0x45)
                    w_last_time = w_new_time
        else: # death
            press_key(0x50)
            screenshot(window_path)
            sleep(1)
            for shop in shop_list:
                shop_path = sub_pic_file + shop
                result = matchImg(window_path, shop_path)
                if result:
                    move_click(result['result'], False)
            press_key(0x50)
        new_time = time.time()
        if new_time - last_time > 12:
            tb_state = get_tb_state()
            if tb_state != 0:
                break
        sleep(8)
    return tb_state



def get_center(rect): # ((1087, 1047), (1087, 1075), (1119, 1047), (1119, 1075))
    w = (rect[0][0] + rect[2][0]) // 2
    h = (rect[0][1] + rect[1][1]) // 2
    return (w,h)