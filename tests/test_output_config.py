import unittest
from pathlib import Path
from unittest.mock import patch

from gdo.snapvid.method.snapvid import capture_with_config


class OutputConfigTest(unittest.TestCase):
    @patch('gdo.snapvid.method.snapvid.capture')
    @patch('gdo.snapvid.method.snapvid.ModuleLoader.instance')
    def test_uses_video_folder_when_available(self, loader, capture):
        video = loader.return_value.get_module.return_value
        video.is_enabled.return_value = True
        video.temp_media_dir.return_value = Path('/example/video')

        capture_with_config(5, None, ':0')

        video.temp_media_dir.assert_called_once_with('video')
        capture.assert_called_once_with(5, Path('/example/video/snapvid'), ':0')

    @patch('gdo.snapvid.method.snapvid.capture')
    @patch('gdo.snapvid.method.snapvid.ModuleLoader.instance')
    def test_preserves_override_and_standalone_default(self, loader, capture):
        video = loader.return_value.get_module.return_value
        capture_with_config(5, '/custom', ':0')
        capture.assert_called_once_with(5, '/custom', ':0')
        video.temp_media_dir.assert_not_called()

        capture.reset_mock()
        video.is_enabled.return_value = False
        capture_with_config(5, None, ':0')
        capture.assert_called_once_with(5, None, ':0')
        video.temp_media_dir.assert_not_called()
