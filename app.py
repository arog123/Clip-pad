import sys
import json
from pathlib import Path
import queue  # For thread-safe hotkey signaling
import pyperclip
from pynput import keyboard
import rumps  # pip install rumps

class ClipboardManager(rumps.App):
    def __init__(self):
        super().__init__(name="Clipboard", title="📋", quit_button=None)  # Use clipboard emoji as icon/title
        self.history = []
        self.max_items = 50
        self.last_clipboard = ""
        # Setup paths
        self.config_dir = Path.home() / '.clipboard_manager'
        self.config_dir.mkdir(exist_ok=True)
        self.history_file = self.config_dir / 'history.json'
        self.config_file = self.config_dir / 'config.json'
        # Load config and history
        self.load_config()
        self.load_history()
        # Update menu initially
        self.update_menu()
        # Setup hotkey
        self.setup_hotkey()

    @rumps.timer(0.5)  # Check clipboard every 500ms
    def check_clipboard(self, sender):
        try:
            current = pyperclip.paste()
            if current and current != self.last_clipboard and current not in self.history:
                self.history.insert(0, current)
                if len(self.history) > self.max_items:
                    self.history = self.history[:self.max_items]
                self.save_history()
                self.last_clipboard = current
                self.update_menu()  # Update menu after adding new item
        except Exception as e:
            print(f"Error checking clipboard: {e}")

    def update_menu(self):
        self.menu.clear()
        # History submenu
        history_submenu = rumps.MenuItem('History')
        if not self.history:
            history_submenu.add(rumps.MenuItem('No items yet'))
        else:
            for idx, item in enumerate(self.history):
                preview = item[:100] + "..." if len(item) > 100 else item
                preview = preview.replace('\n', ' ').replace('\r', '')
                mi = rumps.MenuItem(preview, callback=lambda sender, i=idx: self.copy_item(i))
                history_submenu.add(mi)
        self.menu.add(history_submenu)
        # Clear History
        self.menu.add(rumps.MenuItem('Clear History', callback=self.clear_history))
        # Settings
        self.menu.add(rumps.MenuItem('Settings', callback=self.show_settings))
        # Separator
        self.menu.add(rumps.separator)
        # Quit
        self.menu.add(rumps.MenuItem('Quit', callback=self.quit_app))

    def copy_item(self, idx):
        if 0 <= idx < len(self.history):
            item = self.history[idx]
            pyperclip.copy(item)
            rumps.notification("Clipboard Manager", "Copied to clipboard", item[:50] + "..." if len(item) > 50 else item)

    def clear_history(self, sender):
        self.history.clear()
        self.save_history()
        self.update_menu()

    def show_settings(self, sender):
        w = rumps.Window(message='Maximum clipboard items (10-200):', title='Settings', default_text=str(self.max_items), dimensions=(200, 50))
        response = w.run()
        if response.clicked:
            try:
                new_max = int(response.text)
                if 10 <= new_max <= 200:
                    self.max_items = new_max
                    self.save_config()
                    if len(self.history) > self.max_items:
                        self.history = self.history[:self.max_items]
                        self.save_history()
                    self.update_menu()
                else:
                    rumps.alert("Value must be between 10 and 200")
            except ValueError:
                rumps.alert("Invalid number")

    def load_history(self):
        try:
            if self.history_file.exists():
                with open(self.history_file, 'r', encoding='utf-8') as f:
                    self.history = json.load(f)
        except Exception as e:
            print(f"Error loading history: {e}")
            self.history = []

    def save_history(self):
        try:
            with open(self.history_file, 'w', encoding='utf-8') as f:
                json.dump(self.history, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"Error saving history: {e}")

    def load_config(self):
        try:
            if self.config_file.exists():
                with open(self.config_file, 'r') as f:
                    config = json.load(f)
                    self.max_items = config.get('max_items', 50)
        except Exception as e:
            print(f"Error loading config: {e}")

    def save_config(self):
        try:
            with open(self.config_file, 'w') as f:
                json.dump({'max_items': self.max_items}, f, indent=2)
        except Exception as e:
            print(f"Error saving config: {e}")

    def setup_hotkey(self):
        self.hotkey_queue = queue.Queue()
        
        def on_hotkey():
            try:
                self.hotkey_queue.put_nowait('show_history')
            except queue.Full:
                pass
        
        self.hotkey = keyboard.GlobalHotKeys({
            '<ctrl>+<shift>+v' if sys.platform != 'darwin' else '<cmd>+<shift>+v': on_hotkey
        })
        try:
            self.hotkey.start()
        except Exception as e:
            print(f"Failed to start hotkey listener: {e}. Ensure Accessibility permissions are granted.")

    @rumps.timer(0.1)  # Poll queue every 100ms
    def _process_hotkey_queue(self, sender):
        try:
            while True:
                msg = self.hotkey_queue.get_nowait()
                if msg == 'show_history':
                    # Simulate click to open menu
                    self.nsstatusitem.button().performClick(None)
        except queue.Empty:
            pass

    def quit_app(self, sender):
        if hasattr(self, 'hotkey'):
            self.hotkey.stop()
        if hasattr(self, 'hotkey_queue'):
            self.hotkey_queue = None
        rumps.quit_application()

if __name__ == '__main__':
    manager = ClipboardManager()
    manager.run()