"""Interactive traffic light configuration generator."""

from config import SimulationConfig
from engine import TrafficSimulatorApp


def print_menu():
    """Display main menu."""
    print("\n" + "="*60)
    print("🚦 交通模擬配置生成器 (Traffic Simulator Config Generator)")
    print("="*60)
    print("\n選擇配置類型:")
    print("1️⃣  水平道路 (Horizontal Road Only)")
    print("2️⃣  垂直道路 (Vertical Road Only)")
    print("3️⃣  十字路口 (Intersection)")
    print("4️⃣  自訂配置 (Custom Configuration)")
    print("5️⃣  預設配置 (Default Configuration)")
    print("0️⃣  退出 (Exit)")
    print("-"*60)


def configure_horizontal():
    """Configure horizontal road only."""
    print("\n📊 水平道路配置")
    print("-"*60)
    
    try:
        num_lights = int(input("輸入交通燈數量 (通常 1-5): "))
        if num_lights < 1:
            print("❌ 需要至少 1 個交通燈")
            return None
        
        # 計算均勻分佈的位置
        spacing = 1200 // (num_lights + 1)
        x_positions = [spacing * i for i in range(1, num_lights + 1)]
        
        config = SimulationConfig(
            traffic_light_x_list=x_positions,
            enable_vertical_road=False
        )
        
        print(f"\n✅ 配置完成!")
        print(f"   交通燈位置 (X): {x_positions}")
        print(f"   總燈數: {len(x_positions)}")
        
        return config
    except ValueError:
        print("❌ 輸入無效")
        return None


def configure_vertical():
    """Configure vertical road only."""
    print("\n📊 垂直道路配置")
    print("-"*60)
    
    try:
        num_lights = int(input("輸入交通燈數量 (通常 1-4): "))
        if num_lights < 1:
            print("❌ 需要至少 1 個交通燈")
            return None
        
        # 計算均勻分佈的位置
        spacing = 600 // (num_lights + 1)
        y_positions = [spacing * i for i in range(1, num_lights + 1)]
        
        config = SimulationConfig(
            traffic_light_x_list=[],
            traffic_light_y_list=y_positions,
            enable_vertical_road=True
        )
        
        print(f"\n✅ 配置完成!")
        print(f"   交通燈位置 (Y): {y_positions}")
        print(f"   總燈數: {len(y_positions)}")
        
        return config
    except ValueError:
        print("❌ 輸入無效")
        return None


def configure_intersection():
    """Configure intersection (both directions)."""
    print("\n📊 十字路口配置")
    print("-"*60)
    
    try:
        num_h = int(input("輸入水平交通燈數量 (通常 2-4): "))
        num_v = int(input("輸入垂直交通燈數量 (通常 2-3): "))
        
        if num_h < 1 or num_v < 1:
            print("❌ 需要至少各 1 個交通燈")
            return None
        
        # 計算位置
        h_spacing = 1200 // (num_h + 1)
        v_spacing = 600 // (num_v + 1)
        
        x_positions = [h_spacing * i for i in range(1, num_h + 1)]
        y_positions = [v_spacing * i for i in range(1, num_v + 1)]
        
        config = SimulationConfig(
            traffic_light_x_list=x_positions,
            traffic_light_y_list=y_positions,
            enable_vertical_road=True
        )
        
        print(f"\n✅ 配置完成!")
        print(f"   水平燈位置 (X): {x_positions}")
        print(f"   垂直燈位置 (Y): {y_positions}")
        print(f"   總燈數: {len(x_positions) + len(y_positions)}")
        
        return config
    except ValueError:
        print("❌ 輸入無效")
        return None


def configure_custom():
    """Configure custom positions."""
    print("\n📊 自訂配置")
    print("-"*60)
    
    try:
        print("\n💡 輸入水平交通燈 X 座標")
        print("   (例: 300,600,900 或按 Enter 跳過)")
        h_input = input("水平位置: ").strip()
        
        if h_input:
            x_positions = [float(x.strip()) for x in h_input.split(",")]
        else:
            x_positions = []
        
        print("\n💡 輸入垂直交通燈 Y 座標")
        print("   (例: 150,450 或按 Enter 跳過)")
        v_input = input("垂直位置: ").strip()
        
        if v_input:
            y_positions = [float(y.strip()) for y in v_input.split(",")]
        else:
            y_positions = []
        
        if not x_positions and not y_positions:
            print("❌ 至少需要一個方向的交通燈")
            return None
        
        config = SimulationConfig(
            traffic_light_x_list=x_positions,
            traffic_light_y_list=y_positions,
            enable_vertical_road=len(y_positions) > 0
        )
        
        print(f"\n✅ 配置完成!")
        print(f"   水平燈位置 (X): {x_positions if x_positions else '無'}")
        print(f"   垂直燈位置 (Y): {y_positions if y_positions else '無'}")
        print(f"   總燈數: {len(x_positions) + len(y_positions)}")
        
        return config
    except ValueError:
        print("❌ 輸入格式無效")
        return None


def show_config_summary(config):
    """Show configuration summary and ask to run."""
    print("\n" + "="*60)
    print("📋 配置摘要")
    print("="*60)
    print(f"窗口大小: {config.window_width} × {config.window_height}")
    print(f"車道數: {config.num_lanes}")
    print(f"水平交通燈: {len(config.traffic_light_x_list)}")
    print(f"垂直交通燈: {len(config.traffic_light_y_list)}")
    print(f"總交通燈: {len(config.traffic_light_x_list) + len(config.traffic_light_y_list)}")
    print("="*60)
    
    response = input("\n🚀 現在啟動模擬? (y/n): ").strip().lower()
    return response == 'y'


def main():
    """Main interactive menu."""
    while True:
        print_menu()
        choice = input("選擇 (0-5): ").strip()
        
        config = None
        
        if choice == '1':
            config = configure_horizontal()
        elif choice == '2':
            config = configure_vertical()
        elif choice == '3':
            config = configure_intersection()
        elif choice == '4':
            config = configure_custom()
        elif choice == '5':
            config = SimulationConfig()
            print("\n✅ 使用預設配置")
        elif choice == '0':
            print("\n👋 退出。謝謝使用!")
            break
        else:
            print("\n❌ 無效選擇")
            continue
        
        if config is None:
            continue
        
        if show_config_summary(config):
            print("\n▶️  啟動模擬...\n")
            app = TrafficSimulatorApp(config)
            try:
                app.run()
            except KeyboardInterrupt:
                print("\n⏹️  模擬已停止")
        
        again = input("\n🔄 是否繼續? (y/n): ").strip().lower()
        if again != 'y':
            print("\n👋 謝謝使用!")
            break


if __name__ == "__main__":
    main()
