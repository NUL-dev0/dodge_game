import pygame
import config
import random

# ========================================
# 敵クラス
# ========================================

class Enemy:
    """
    敵を管理するクラス
    画面上部からランダムな位置で出現し、下方向に移動する
    """
    
    def __init__(self):
        """敵の初期化"""
        # 敵のサイズ
        self.width = config.ENEMY_SIZE
        self.height = config.ENEMY_SIZE
        
        # 初期位置：画面上部のランダムなx位置
        self.x = random.randint(0, config.SCREEN_WIDTH - self.width)
        self.y = -self.height  # 画面上部（見えない位置）から開始
        
        # 移動速度（ランダムに設定して難易度を上げる）
        self.speed = random.randint(config.ENEMY_SPEED_MIN, config.ENEMY_SPEED_MAX)
        
        # 色
        self.color = config.ENEMY_COLOR
    
    def update(self):
        """
        敵の位置を更新
        下方向に移動し、画面下部を超えたらリセット
        """
        # 下方向に移動
        self.y += self.speed
        
        # 画面下部を超えたらリセット
        if self.y > config.SCREEN_HEIGHT:
            self.reset()
    
    def draw(self, screen):
        """
        敵を画面に描画
        
        Args:
            screen: Pygame のサーフェスオブジェクト
        """
        pygame.draw.rect(screen, self.color, 
                        (self.x, self.y, self.width, self.height))
    
    def get_rect(self):
        """
        敵の矩形を取得（衝突判定用）
        
        Returns:
            pygame.Rect: 敵の矩形
        """
        return pygame.Rect(self.x, self.y, self.width, self.height)
    
    def reset(self):
        """
        敵を画面上部にリセット
        ランダムなx位置で再出現
        """
        self.x = random.randint(0, config.SCREEN_WIDTH - self.width)
        self.y = -self.height