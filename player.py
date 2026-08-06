from splashkit import *

def main():
    window = open_window("Music Player", 600, 400)

    while not quit_requested():
        process_events()

        if key_typed(KeyCode.return_key):
            break

        clear_screen(color_white())
        draw_text_no_font_no_size("=======================================", color_black(), 150, 40)
        draw_text_no_font_no_size("   Welcome to the Music Player! ", color_black(), 150, 60)
        draw_text_no_font_no_size("=======================================", color_black(), 150, 80)
        draw_text_no_font_no_size(".           Press Enter         ", color_black(), 150, 100)
        refresh_screen()

   
    while True: 
        track_to_play = None

        while not quit_requested() and track_to_play is None:
            process_events()
            
            if key_typed(KeyCode.num_1_key):
                track_to_play = load_music("Track 1", "Pretty_Little_Baby.mp3")
            elif key_typed(KeyCode.num_2_key):
                track_to_play = load_music("Track 2", "This_fire.mp3")
            elif key_typed(KeyCode.num_3_key):
                track_to_play = load_music("Track 3", "everything_u_are.mp3")
            elif key_typed(KeyCode.num_4_key):
                track_to_play = load_music("Track 4","Ado綺羅.mp3")
                
            clear_screen(color_white())
            
            draw_text_no_font_no_size("Playlist:", color_black(), 250, 40)
            draw_text_no_font_no_size("[1] Pretty Little Baby - Ayunda Risu", color_pink(), 150, 60)
            draw_text_no_font_no_size("[2] This fffire - Franz ferdinand", color_orange(), 150, 80)
            draw_text_no_font_no_size("[3] Everything u are - Hindia", color_gray(), 150, 100)
            draw_text_no_font_no_size("[4] Kira - Ado", color_dark_blue(), 150, 120)


            refresh_screen()


        if track_to_play is None or quit_requested(): 
            break
        
        play_music(track_to_play)
        is_paused = False

        while not quit_requested():
            process_events()
            
            if key_typed(KeyCode.space_key):
                if is_paused:
                    resume_music()
                    is_paused = False
                else:
                    pause_music()
                    is_paused = True
            
           
            if key_typed(KeyCode.left_key):
                break


            clear_screen(color_white())
            
            if is_paused:
                draw_text_no_font_no_size(">>> MUSIC PAUSED <<<", color_red(), 200, 150)
            else:
                draw_text_no_font_no_size(">>> PLAYING MUSIC <<<", color_light_green(), 200, 150)
                
            draw_text_no_font_no_size("Pause/Resume", color_gray(), 230, 180)
            draw_text_no_font_no_size("Back", color_black(), 230, 200)
            draw_text_no_font_no_size("Stop & exit", color_gray(), 230, 220)
            
            refresh_screen()

        
        stop_music() 
        free_music(track_to_play)
       
        if quit_requested():
            break
        
    close_window(window)


if __name__ == "__main__":
    main()