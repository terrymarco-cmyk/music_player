from splashkit import *


def main():
    window = open_window("Music Player", 600, 400)

    track_to_play = None
    
   
    while not quit_requested() and track_to_play is None:
        process_events()
        
        if key_typed(KeyCode.num_1_key):
            track_to_play = load_music("Track1", "Pretty_Little_Baby.mp3")
        elif key_typed(KeyCode.num_2_key):
            track_to_play = load_music("Track2", "This_fire.mp3")
        elif key_typed(KeyCode.num_3_key):
            track_to_play = load_music("Track3", "everything_u_are.mp3")
            
        clear_screen(color_white())
        
        draw_text_no_font_no_size("=======================================", color_black(), 50, 40)
        draw_text_no_font_no_size("   Welcome to the Music Player! ", color_black(), 50, 60)
        draw_text_no_font_no_size("=======================================", color_black(), 50, 80)
        
        draw_text_no_font_no_size("Please press a key on your keyboard to pick a track:", color_black(), 50, 120)
        draw_text_no_font_no_size("[1] Risu (Pretty_Little_Baby.mp3)", color_pink(), 70, 150)
        draw_text_no_font_no_size("[2] David (This_fire.mp3)", color_blue(), 70, 180)
        draw_text_no_font_no_size("[3] David (everything_u_are.mp3)", color_green(), 70, 210)

        
        refresh_screen()

    if track_to_play is None:
        close_window(window)
        return

    play_music(track_to_play)
    is_paused = False

    while not quit_requested():
        process_events()
        
        if mouse_clicked(MouseButton.left_button):
            if is_paused:
                resume_music()
                is_paused = False
            else:
                pause_music()
                is_paused = True
        
        clear_screen(color_white())
        
        if is_paused:
            draw_text_no_font_no_size(">>> MUSIC PAUSED <<<", color_red(), 150, 120)
        else:
            draw_text_no_font_no_size(">>> PLAYING MUSIC <<<", color_green(), 150, 120)
            
        draw_text_no_font_no_size("Left Click to Pause/Resume.", color_gray(), 130, 160)
        draw_text_no_font_no_size("Close window to stop.", color_gray(), 155, 180)
        
        refresh_screen()

    stop_music()
    free_music(track_to_play)
    close_window(window)


if __name__ == "__main__":
    main()