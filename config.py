# ========================================
# ゲーム設定ファイル
# ========================================

# 画面設定
SCREEN_WIDTH = 800          # 画面幅（ピクセル）
SCREEN_HEIGHT = 600         # 画面高さ（ピクセル）
SCREEN_TITLE = "Dodge Game" # ゲームタイトル

# フレームレート
FPS = 60                    # 1秒間のフレーム数

# 色定義（RGB値）
COLOR_WHITE = (255, 255, 255)   # 白
COLOR_BLACK = (0, 0, 0)         # 黒
COLOR_RED = (255, 0, 0)         # 赤
COLOR_BLUE = (0, 0, 255)        # 青
COLOR_GREEN = (0, 255, 0)       # 緑
COLOR_YELLOW = (255, 255, 0)    # 黄色

# プレイヤー設定
PLAYER_SPEED = 5            # プレイヤーの移動速度（ピクセル/フレーム）
PLAYER_SIZE = 30            # プレイヤーのサイズ（ピクセル）
PLAYER_COLOR = COLOR_BLUE   # プレイヤーの色
PLAYER_INITIAL_Y_OFFSET = 20  # 画面下部からのオフセット（ピクセル）

# 敵設定
ENEMY_SPEED_MIN = 2         # 敵の最小移動速度（ピクセル/フレーム）
ENEMY_SPEED_MAX = 5         # 敵の最大移動速度（ピクセル/フレーム）
ENEMY_SIZE = 30             # 敵のサイズ（ピクセル）
ENEMY_COUNT = 3             # 敵の数
ENEMY_COLOR = COLOR_RED     # 敵の色

# フォントサイズ
FONT_SIZE_LARGE = 36        # 大（タイトル用）
FONT_SIZE_MEDIUM = 24       # 中（スコア表示用）
FONT_SIZE_SMALL = 18        # 小（その他テキスト用）

# ゲーム設定
BACKGROUND_COLOR = COLOR_BLACK  # 背景色
INITIAL_SCORE = 0               # 初期スコア

# 新しい背景色オプションを追加
BACKGROUND_COLORS = [
    COLOR_BLACK,
    (50, 50, 50),  # ダークグレー
    (0, 0, 50),    # ダークブルー
    (50, 0, 0)     # ダークレッド
]