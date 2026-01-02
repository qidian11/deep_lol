from time import sleep
from deal_img import out_search_loop,in_game_loop
from deal_img import get_tb_state

window_path = './img/window/window.png'
sub_pic_file = './sub_pic'


def main():
    while True:
        sleep(3)
        tb_state = get_tb_state()
        print('tb_state:', tb_state)
        if tb_state == 2:
            tb_state = out_search_loop(tb_state)
        elif tb_state == 0:
            tb_state = in_game_loop(tb_state)
        else:
            sleep(20)
            tb_state = get_tb_state()



if __name__ == "__main__":
    main()