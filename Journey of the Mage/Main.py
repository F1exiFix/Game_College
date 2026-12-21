        import Assets
        from Settings import *

        count = 0
        running = True
        while running:
                count += 1
                if count == 60:
                        screen.blit(Assets.image_screen_splash_0,(WIDTH,HEIGHT))
                        Assets.sound_splash_screen.play()
                if count >= 200:
                        screen.blit(Assets.image_screen_splash_1,(WIDTH,HEIGHT))
                        for event in pygame.event.get():
                                if event.type == pygame.KEYDOWN:
                                        if event.key == pygame.K_SPACE:
                                                Assets.sound_apply.play()
                                                running = False
                                                import Menu
                                                Menu.menu()
                pygame.display.flip()
                clock.tick(FPS)
        pygame.quit()
