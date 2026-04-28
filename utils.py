import pygame
import config

# ========================================
# ユーティリティ関数
# ========================================

# グローバル変数でキー状態を管理（連続キー入力を防ぐ）
_last_key_press = {}


def init_pygame():
    """
    Pygameを初期化し、ゲームウィンドウを作成
    
    Returns:
        pygame.Surface: ゲームウィンドウ（スクリーン）
    """
    # Pygameを初期化
    pygame.init()
    
    # ゲームウィンドウを作成
    screen = pygame.display.set_mode(
        (config.SCREEN_WIDTH, config.SCREEN_HEIGHT)
    )
    
    # ウィンドウタイトルを設定
    pygame.display.set_caption(config.SCREEN_TITLE)
    
    return screen


def create_clock():
    """
    Pygame Clock オブジェクトを作成
    FPS管理に使用
    
    Returns:
        pygame.time.Clock: Clock オブジェクト
    """
    return pygame.time.Clock()


def handle_game_over_input(keys, game):
    """
    ゲームオーバー時のキー入力処理
    連続キー入力を防ぐため、キー状態を管理
    
    Args:
        keys: pygame.key.get_pressed()の戻り値
        game: Game オブジェクト
    
    Returns:
        bool: ゲーム終了フラグ（Qキー押下でTrue）
    """
    global _last_key_press
    
    # Rキー：ゲームをリセット（1回のみ）
    if keys[pygame.K_r] and not _last_key_press.get(pygame.K_r, False):
        game.reset_game()
        _last_key_press[pygame.K_r] = True
        return False
    elif not keys[pygame.K_r]:
        _last_key_press[pygame.K_r] = False
    
    # Qキー：ゲーム終了（1回のみ）
    if keys[pygame.K_q] and not _last_key_press.get(pygame.K_q, False):
        _last_key_press[pygame.K_q] = True
        return True
    elif not keys[pygame.K_q]:
        _last_key_press[pygame.K_q] = False
    
    # その他：ゲーム継続
    return False


def handle_quit_event():
    """
    Pygameのイベント処理
    ウィンドウを閉じるボタンが押されたかチェック
    
    Returns:
        bool: ウィンドウを閉じるボタンが押されたらTrue
    """
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            return True
    
    return False
