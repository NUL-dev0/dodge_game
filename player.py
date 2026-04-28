import pygame
import config

# ========================================
# プレイヤークラス
# ========================================

class Player:
    """
    プレイヤーを管理するクラス
    キー入力に基づいて移動し、画面内に留まる
    """
    
    def __init__(self):
        """プレイヤーの初期化"""
        # プレイヤーのサイズ
        self.width = config.PLAYER_SIZE
        self.height = config.PLAYER_SIZE
        
        # 初期位置：画面中央下部
        self.x = config.SCREEN_WIDTH // 2 - self.width // 2
        self.y = config.SCREEN_HEIGHT - self.height - config.PLAYER_INITIAL_Y_OFFSET
        
        # 移動速度
        self.speed = config.PLAYER_SPEED
        
        # 色
        self.color = config.PLAYER_COLOR
    
    def update(self, keys):
        """
        キー入力に基づいてプレイヤーの位置を更新
        
        Args:
            keys: pygame.key.get_pressed()の戻り値
        """
        # 左移動（左矢印キーまたはAキー）
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.x -= self.speed
        
        # 右移動（右矢印キーまたはDキー）
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.x += self.speed
        
        # 上移動（上矢印キーまたはWキー）
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            self.y -= self.speed
        
        # 下移動（下矢印キーまたはSキー）
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            self.y += self.speed
        
        # 画面端判定：左右
        if self.x < 0:
            self.x = 0
        elif self.x + self.width > config.SCREEN_WIDTH:
            self.x = config.SCREEN_WIDTH - self.width
        
        # 画面端判定：上下
        if self.y < 0:
            self.y = 0
        elif self.y + self.height > config.SCREEN_HEIGHT:
            self.y = config.SCREEN_HEIGHT - self.height
    
    def draw(self, screen):
        """
        プレイヤーを画面に描画
        
        Args:
            screen: Pygame のサーフェスオブジェクト
        """
        pygame.draw.rect(screen, self.color, 
                        (self.x, self.y, self.width, self.height))
    
    def get_rect(self):
        """
        プレイヤーの矩形を取得（衝突判定用）
        
        Returns:
            pygame.Rect: プレイヤーの矩形
        """
        return pygame.Rect(self.x, self.y, self.width, self.height)