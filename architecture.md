# Dodge Game - アーキテクチャドキュメント

## 📊 プログラム全体の構成図

```mermaid
graph TB
    subgraph "メインプログラム"
        main["main.py<br/>(ゲーム起動・メインループ)"]
    end
    
    subgraph "設定・ユーティリティ"
        config["config.py<br/>(設定値)"]
        utils["utils.py<br/>(ユーティリティ関数)"]
    end
    
    subgraph "ゲーム管理"
        game["game.py<br/>(ゲーム状態管理)"]
    end
    
    subgraph "ゲームオブジェクト"
        player["player.py<br/>(プレイヤー)"]
        enemy["enemy.py<br/>(敵)"]
    end
    
    main -->|使用| config
    main -->|使用| utils
    main -->|使用| game
    game -->|使用| config
    game -->|使用| player
    game -->|使用| enemy
    player -->|参照| config
    enemy -->|参照| config
    utils -->|参照| config
```

## 🔄 メインループの流れ

```mermaid
graph TD
    A["main() 開始"] --> B["Pygame 初期化"]
    B --> C["ウィンドウ作成"]
    C --> D["Clock 作成"]
    D --> E["Game オブジェクト作成"]
    E --> F{"running = True?"}
    
    F -->|YES| G["イベント処理"]
    G --> H["キー入力取得"]
    H --> I{"ゲームオーバー?"}
    
    I -->|YES| J["ゲームオーバー入力処理"]
    I -->|NO| K["ゲーム更新"]
    
    J --> L["画面クリア"]
    K --> L
    
    L --> M["ゲーム描画"]
    M --> N["画面更新"]
    N --> O["FPS 制御"]
    O --> P{"終了?"}
    
    P -->|NO| F
    P -->|YES| Q["pygame.quit()"]
    Q --> R["プログラム終了"]
```

## 🎮 Game クラスの関数構成

```mermaid
graph LR
    subgraph "Game クラス"
        init["__init__<br/>初期化"]
        update["update<br/>ゲーム更新"]
        draw["draw<br/>画面描画"]
        check["check_collision<br/>衝突判定"]
        reset["reset_game<br/>ゲームリセット"]
        is_over["is_game_over<br/>状態取得"]
        get_score["get_score<br/>スコア取得"]
    end
    
    init --> update
    update --> check
    check --> draw
    draw --> is_over
    is_over --> reset
    reset --> init
    update --> get_score
```

## 👤 Player クラスの関数構成

```mermaid
graph LR
    subgraph "Player クラス"
        init["__init__<br/>初期化"]
        update["update<br/>位置更新"]
        draw["draw<br/>描画"]
        get_rect["get_rect<br/>矩形取得"]
    end
    
    init --> update
    update --> draw
    draw --> get_rect
```

## 👾 Enemy クラスの関数構成

```mermaid
graph LR
    subgraph "Enemy クラス"
        init["__init__<br/>初期化"]
        update["update<br/>位置更新"]
        draw["draw<br/>描画"]
        reset["reset<br/>リセット"]
        get_rect["get_rect<br/>矩形取得"]
    end
    
    init --> update
    update --> reset
    reset --> draw
    draw --> get_rect
```

## 🛠️ utils.py の関数構成

```mermaid
graph LR
    subgraph "utils.py"
        init["init_pygame<br/>Pygame初期化"]
        clock["create_clock<br/>Clock作成"]
        quit["handle_quit_event<br/>終了イベント"]
        input["handle_game_over_input<br/>キー入力処理"]
    end
    
    init --> clock
    clock --> quit
    quit --> input
```

## 📊 クラス間の依存関係

```mermaid
graph TB
    config["config.py<br/>(設定値)"]
    
    player["Player<br/>プレイヤー"]
    enemy["Enemy<br/>敵"]
    game["Game<br/>ゲーム管理"]
    
    config -->|参照| player
    config -->|参照| enemy
    config -->|参照| game
    
    game -->|管理| player
    game -->|管理| enemy
    
    player -->|衝突判定| enemy
```

## 🎯 ゲーム更新フロー（毎フレーム）

```mermaid
graph TD
    A["フレーム開始"] --> B["キー入力取得"]
    B --> C["プレイヤー更新"]
    C --> D["敵更新"]
    D --> E["スコア加算判定"]
    E --> F["衝突判定"]
    F --> G{"衝突?"}
    
    G -->|YES| H["ゲームオーバー"]
    G -->|NO| I["画面描画"]
    
    H --> J["ゲームオーバー画面表示"]
    I --> J
    
    J --> K["画面更新"]
    K --> L["FPS制御"]
    L --> M["フレーム終了"]
```

## 📈 スコア加算ロジック

```mermaid
graph TD
    A["敵の y 位置チェック"] --> B{"敵が画面上部?<br/>y < 0"}
    
    B -->|NO| C["フラグをリセット"]
    B -->|YES| D{"スコア加算済み?<br/>flag = True"}
    
    D -->|YES| E["何もしない"]
    D -->|NO| F["スコア加算"]
    F --> G["フラグを立てる"]
    
    C --> H["次のフレーム"]
    E --> H
    G --> H
```

## 🎮 ゲームオーバー時のキー入力処理

```mermaid
graph TD
    A["キー入力"] --> B{"R キー?"}
    
    B -->|YES| C["ゲームリセット"]
    B -->|NO| D{"Q キー?"}
    
    D -->|YES| E["ゲーム終了"]
    D -->|NO| F["何もしない"]
    
    C --> G["ゲーム再開"]
    E --> H["プログラム終了"]
    F --> I["ゲームオーバー画面表示"]
```

## 📁 ファイル構成

```
dodge_game/
├── config.py          # 設定値（画面サイズ、色、速度など）
├── player.py          # プレイヤークラス
├── enemy.py           # 敵クラス
├── game.py            # ゲーム管理クラス
├── utils.py           # ユーティリティ関数
├── main.py            # メインプログラム
└── architecture.md    # このファイル
```

## 🔗 関数呼び出しの流れ

### ゲーム起動時
```
main()
  ├─ utils.init_pygame()
  ├─ utils.create_clock()
  └─ Game()
      ├─ Player()
      └─ Enemy() × 3
```

### メインループ（毎フレーム）
```
main() ループ内
  ├─ utils.handle_quit_event()
  ├─ pygame.key.get_pressed()
  ├─ game.is_game_over()
  ├─ game.update(keys)
  │   ├─ player.update(keys)
  │   ├─ enemy.update() × 3
  │   └─ game.check_collision()
  ├─ game.draw(screen)
  │   ├─ player.draw(screen)
  │   ├─ enemy.draw(screen) × 3
  │   └─ game._draw_score(screen)
  ├─ pygame.display.flip()
  └─ clock.tick(60)
```

### ゲームオーバー時
```
game.is_game_over() = True
  ├─ utils.handle_game_over_input(keys, game)
  │   ├─ R キー → game.reset_game()
  │   └─ Q キー → running = False
  └─ game.draw(screen)
      └─ game._draw_game_over(screen)
```

