import pytest
import json
from pathlib import Path
from unittest.mock import MagicMock, patch
import tempfile
import shutil

from app import ClipboardManager


@pytest.fixture
def temp_config_dir():
    """Create a temporary config directory for testing."""
    temp_dir = Path(tempfile.mkdtemp())
    config_dir = temp_dir / '.clipboard_manager'
    config_dir.mkdir(exist_ok=True)
    yield config_dir
    shutil.rmtree(temp_dir, ignore_errors=True)


@pytest.fixture
def mock_clipboard_manager(temp_config_dir, monkeypatch):
    """Create a minimal ClipboardManager for testing core functionality."""
    # Mock Path.home to use temp directory
    monkeypatch.setattr(Path, 'home', lambda: temp_config_dir.parent)
    
    # Mock rumps.App base class
    class MockRumpsApp:
        def __init__(self, *args, **kwargs):
            self.menu = MagicMock()
    
    monkeypatch.setattr('app.rumps.App', MockRumpsApp)
    monkeypatch.setattr('app.rumps.timer', lambda interval: lambda func: func)
    monkeypatch.setattr('app.keyboard.GlobalHotKeys', MagicMock)
    
    # Create manager instance
    manager = ClipboardManager()
    
    return manager


class TestClipboardCore:
    """Test core clipboard functionality."""
    
    def test_new_clipboard_content_is_saved(self, mock_clipboard_manager, monkeypatch):
        """Test that copying new text saves it to history."""
        # Mock pyperclip to return new content
        monkeypatch.setattr('app.pyperclip.paste', lambda: "New copied text")
        
        # Simulate clipboard check
        mock_clipboard_manager.check_clipboard(None)
        
        # Verify text is in history
        assert "New copied text" in mock_clipboard_manager.history
        assert len(mock_clipboard_manager.history) == 1
    
    def test_multiple_copies_are_saved_in_order(self, mock_clipboard_manager, monkeypatch):
        """Test that multiple clipboard operations are saved in reverse chronological order."""
        items = ["First item", "Second item", "Third item"]
        
        for item in items:
            monkeypatch.setattr('app.pyperclip.paste', lambda i=item: i)
            mock_clipboard_manager.check_clipboard(None)
        
        # Most recent should be first
        assert mock_clipboard_manager.history[0] == "Third item"
        assert mock_clipboard_manager.history[1] == "Second item"
        assert mock_clipboard_manager.history[2] == "First item"
    
    def test_selecting_item_copies_to_clipboard(self, mock_clipboard_manager, monkeypatch):
        """Test that selecting an item from history copies it to clipboard."""
        # Setup history
        mock_clipboard_manager.history = ["Item 1", "Item 2", "Item 3"]
        
        # Mock pyperclip.copy
        copied_text = None
        def mock_copy(text):
            nonlocal copied_text
            copied_text = text
        
        monkeypatch.setattr('app.pyperclip.copy', mock_copy)
        
        # Mock notification to avoid errors
        monkeypatch.setattr('app.rumps.notification', MagicMock())
        
        # Select item at index 1
        mock_clipboard_manager.copy_item(1)
        
        # Verify it was copied
        assert copied_text == "Item 2"
    
    def test_duplicate_content_not_saved(self, mock_clipboard_manager, monkeypatch):
        """Test that duplicate clipboard content is not saved again."""
        # Add initial item
        monkeypatch.setattr('app.pyperclip.paste', lambda: "Same text")
        mock_clipboard_manager.check_clipboard(None)
        
        # Try to add the same text again
        mock_clipboard_manager.check_clipboard(None)
        
        # Should only appear once
        assert len(mock_clipboard_manager.history) == 1
    
    def test_history_respects_max_items(self, mock_clipboard_manager, monkeypatch):
        """Test that history doesn't exceed max_items limit."""
        mock_clipboard_manager.max_items = 5
        
        # Add 10 items
        for i in range(10):
            text = f"Item {i}"
            monkeypatch.setattr('app.pyperclip.paste', lambda t=text: t)
            mock_clipboard_manager.check_clipboard(None)
        
        # Should only keep 5 most recent
        assert len(mock_clipboard_manager.history) == 5
        assert mock_clipboard_manager.history[0] == "Item 9"


class TestPersistence:
    """Test saving and loading clipboard history."""
    
    def test_history_is_saved_and_loaded(self, mock_clipboard_manager):
        """Test that history persists across sessions."""
        # Add items to history
        mock_clipboard_manager.history = ["Item 1", "Item 2", "Item 3"]
        mock_clipboard_manager.save_history()
        
        # Clear history
        mock_clipboard_manager.history = []
        
        # Load history
        mock_clipboard_manager.load_history()
        
        # Verify history was restored
        assert len(mock_clipboard_manager.history) == 3
        assert "Item 1" in mock_clipboard_manager.history
        assert "Item 2" in mock_clipboard_manager.history
    
    def test_config_is_saved_and_loaded(self, mock_clipboard_manager):
        """Test that configuration persists."""
        # Change max_items
        mock_clipboard_manager.max_items = 100
        mock_clipboard_manager.save_config()
        
        # Reset to default
        mock_clipboard_manager.max_items = 50
        
        # Load config
        mock_clipboard_manager.load_config()
        
        # Verify config was restored
        assert mock_clipboard_manager.max_items == 100


class TestClearHistory:
    """Test clearing clipboard history."""
    
    def test_clear_removes_all_items(self, mock_clipboard_manager):
        """Test that clearing history removes all items."""
        # Add items
        mock_clipboard_manager.history = ["Item 1", "Item 2", "Item 3"]
        
        # Clear
        mock_clipboard_manager.clear_history(None)
        
        # Verify empty
        assert len(mock_clipboard_manager.history) == 0


if __name__ == '__main__':
    pytest.main([__file__, '-v'])