import pygame
import config
import utils
from game import Game

# ========================================
# メインプログラム
# ========================================

def main():
    """
    ゲームのメインループ
    ゲーム初期化、ループ、終了処理を実行
    """
    try:
        # Pygameを初期化し、ゲームウィンドウを作成
        screen = utils.init_pygame()
        
        # Clock オブジェクトを作成（FPS制御用）
        clock = utils.create_clock()
        
        # ゲームを初期化
        game = Game()
        
        # メインループフラグ
        running = True
        
        # ========================================
        # メインループ
        # ========================================
        while running:
            # ウィンドウクローズボタンのチェック
            if utils.handle_quit_event():
                running = False
            
            # キー入力を取得
            keys = pygame.key.get_pressed()
            
            # ゲームオーバー時の処理
            if game.is_game_over():
                # ゲームオーバー時のキー入力処理
                quit_flag = utils.handle_game_over_input(keys, game)
                if quit_flag:
                    running = False
            else:
                # ゲーム実行中の処理
                game.update(keys)
            
            # 画面をクリア（背景色で塗りつぶし）
            # screen.fill(config.BACKGROUND_COLOR)
            
            # ゲーム画面を描画
            game.draw(screen)
            
            # 画面を更新
            pygame.display.flip()
            
            # FPS制御
            clock.tick(config.FPS)
    
    except Exception as e:
        # エラーが発生した場合、メッセージを表示
        print(f"エラーが発生しました: {e}")
        import traceback
        traceback.print_exc()
    
    finally:
        # ========================================
        # ゲーム終了処理
        # ========================================
        pygame.quit()


# プログラムのエントリーポイント
if __name__ == "__main__":
    print("=" * 40)
    print("=== Dodge Game を起動しました ===")
    print("=" * 40)
    print("操作方法:")
    print("  移動: 矢印キー または WASD")
    print("  リスタート（ゲームオーバー時）: R キー")
    print("  終了（ゲームオーバー時）: Q キー")
    print("=" * 40)
    
    main()
    
    print("ゲームを終了しました。")
