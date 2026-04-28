import pygame
import config
from player import Player
from enemy import Enemy
import random #追加

# ========================================
# ゲーム管理クラス
# ========================================

class Game:
    """
    ゲーム全体を管理するクラス
    プレイヤー、敵、スコア、ゲーム状態を管理
    """
    
    def __init__(self):
        """ゲームの初期化"""
        # プレイヤーの作成
        self.player = Player()
        
        # 敵リストの作成
        self.enemies = []
        for _ in range(config.ENEMY_COUNT):
            self.enemies.append(Enemy())
        
        # ゲーム状態
        self.is_running = True
        self.game_over = False
        
        # スコア
        self.score = config.INITIAL_SCORE
        
        # 敵のリセットフラグを追跡（スコア加算判定用）
        self.enemy_reset_flags = [False] * config.ENEMY_COUNT
    
        # ランダムな背景色を選択
        self.current_background_color = random.choice(config.BACKGROUND_COLORS) #追加

    def update(self, keys):
        """
        ゲーム状態を更新
        プレイヤーと敵を更新し、衝突判定を実行
        
        Args:
            keys: pygame.key.get_pressed()の戻り値
        """
        if self.game_over:
            return
        
        # プレイヤーの更新
        self.player.update(keys)
        
        # 敵の更新とスコア加算判定
        for i, enemy in enumerate(self.enemies):
            # 敵が画面上部にあり、まだリセットされていない場合
            if enemy.y < 0 and not self.enemy_reset_flags[i]:
                self.score += 1
                self.enemy_reset_flags[i] = True
            # 敵が画面下部を超えた場合、フラグをリセット
            elif enemy.y >= 0:
                self.enemy_reset_flags[i] = False
            
            # 敵の位置を更新
            enemy.update()
        
        # 衝突判定
        self.check_collision()
    
    def check_collision(self):
        """
        プレイヤーと敵の衝突判定
        衝突したらゲームオーバー
        """
        player_rect = self.player.get_rect()
        
        for enemy in self.enemies:
            enemy_rect = enemy.get_rect()
            
            # 矩形同士の衝突判定
            if player_rect.colliderect(enemy_rect):
                self.game_over = True
    
    def draw(self, screen):
        """
        ゲーム画面を描画
        プレイヤー、敵、スコア、ゲームオーバー画面を描画
        
        Args:
            screen: Pygame のサーフェスオブジェクト
        """

        # 現在のランダムな背景色で塗りつぶし
        screen.fill(self.current_background_color) # <-- これを追加

        # プレイヤーの描画
        self.player.draw(screen)
        
        # 敵の描画
        for enemy in self.enemies:
            enemy.draw(screen)
        
        # スコア表示
        self._draw_score(screen)
        
        # ゲームオーバー画面
        if self.game_over:
            self._draw_game_over(screen)
    
    def _draw_score(self, screen):
        """
        スコアを画面に表示
        
        Args:
            screen: Pygame のサーフェスオブジェクト
        """
        # フォント設定
        font = pygame.font.Font(None, config.FONT_SIZE_MEDIUM)
        
        # スコアテキスト作成
        score_text = font.render(f"Score: {self.score}", True, config.COLOR_WHITE)
        
        # 画面上部左側に表示
        screen.blit(score_text, (10, 10))
    
    def _draw_game_over(self, screen):
        """
        ゲームオーバー画面を表示
        
        Args:
            screen: Pygame のサーフェスオブジェクト
        """
        # 半透明の黒いオーバーレイを作成
        overlay = pygame.Surface((config.SCREEN_WIDTH, config.SCREEN_HEIGHT))
        overlay.set_alpha(128)
        overlay.fill(config.COLOR_BLACK)
        screen.blit(overlay, (0, 0))
        
        # 「GAME OVER」テキスト
        font_large = pygame.font.Font(None, config.FONT_SIZE_LARGE)
        game_over_text = font_large.render("GAME OVER", True, config.COLOR_RED)
        game_over_rect = game_over_text.get_rect(
            center=(config.SCREEN_WIDTH // 2, config.SCREEN_HEIGHT // 2 - 50)
        )
        screen.blit(game_over_text, game_over_rect)
        
        # 最終スコア表示
        font_medium = pygame.font.Font(None, config.FONT_SIZE_MEDIUM)
        final_score_text = font_medium.render(
            f"Final Score: {self.score}", True, config.COLOR_YELLOW
        )
        final_score_rect = final_score_text.get_rect(
            center=(config.SCREEN_WIDTH // 2, config.SCREEN_HEIGHT // 2 + 20)
        )
        screen.blit(final_score_text, final_score_rect)
        
        # リスタート指示
        font_small = pygame.font.Font(None, config.FONT_SIZE_SMALL)
        restart_text = font_small.render(
            "Press R to Restart or Q to Quit", True, config.COLOR_WHITE
        )
        restart_rect = restart_text.get_rect(
            center=(config.SCREEN_WIDTH // 2, config.SCREEN_HEIGHT // 2 + 80)
        )
        screen.blit(restart_text, restart_rect)
    
    def reset_game(self):
        """ゲームをリセット"""
        # 既存の敵リストを明示的にクリア
        self.enemies.clear()
        
        self.player = Player()
        for _ in range(config.ENEMY_COUNT):
            self.enemies.append(Enemy())
        self.is_running = True
        self.game_over = False
        self.score = config.INITIAL_SCORE
        self.enemy_reset_flags = [False] * config.ENEMY_COUNT
    
    def is_game_over(self):
        """
        ゲームオーバー状態を取得
        
        Returns:
            bool: ゲームオーバーならTrue
        """
        return self.game_over
    
    def get_score(self):
        """
        現在のスコアを取得
        
        Returns:
            int: 現在のスコア
        """
        return self.score
