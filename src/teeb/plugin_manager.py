"""Plugin manager for Teeb plugins."""

from importlib.metadata import entry_points
from typing import Any

import yaml

from teeb.plugin import TeebPlugin


class PluginManager:
    """Manages discovery, loading, and execution of Teeb plugins."""

    def __init__(self, config_path: str | None = None):
        """Initialize plugin manager.

        Args:
            config_path: Path to configuration file. If None, uses default config.
        """
        self.config = self._load_config(config_path)
        self.plugins = self._discover_plugins()

    def _load_config(self, config_path: str | None) -> dict[str, Any]:
        """Load configuration from YAML file.

        Args:
            config_path: Path to configuration file

        Returns:
            Configuration dictionary
        """
        default_config = {
            "execution_order": [
                "delete_extra_files",
                "delete_extra_text_files",
                "convert_album_art_to_jpg",
                "move_album_art_files_to_album_dir",
                "what_to_do_with_cue",
                "lower_extentions",
                "change_extensions",
                "non_audio_files_to_lower_case",
                "replace_spaces_with_underscores",
                "clean_up_jpg_album_art_file_names",
                "delete_empty_directories",
            ],
            "plugin_configs": {},
        }

        if config_path is None:
            return default_config

        try:
            with open(config_path, "r") as f:
                user_config = yaml.safe_load(f) or {}
                # Merge user config with defaults
                merged_config = default_config.copy()
                merged_config.update(user_config)
                return merged_config
        except (FileNotFoundError, yaml.YAMLError):
            return default_config

    def _discover_plugins(self) -> dict[str, TeebPlugin]:
        """Discover plugins using entry points and local plugins directory.

        Returns:
            Dictionary of plugin name to plugin instance
        """
        plugins = {}

        # Discover plugins via entry points (modern approach)
        try:
            # For Python 3.10+
            entry_points_group = entry_points(group="teeb.plugins")
        except TypeError:
            # Fallback for Python 3.9
            entry_points_group = entry_points().select(group="teeb.plugins")

        for entry_point in entry_points_group:
            try:
                plugin_class = entry_point.load()
                plugin = plugin_class()
                plugins[plugin.get_name()] = plugin
            except Exception as e:  # noqa: BLE001 - a broken plugin must not stop the others from loading
                print(f"Failed to load plugin {entry_point.name}: {e}")

        # Fallback: Load plugins from local plugins directory
        try:
            from teeb.plugins import core

            # Import all plugin classes from core module
            plugin_classes = [
                core.DeleteExtraFilesPlugin,
                core.DeleteExtraTextFilesPlugin,
                core.ConvertAlbumArtToJpgPlugin,
                core.MoveAlbumArtFilesToAlbumDirPlugin,
                core.WhatToDoWithCuePlugin,
                core.ChangeExtensionsPlugin,
                core.NonAudioFilesToLowerCasePlugin,
                core.ReplaceSpacesWithUnderscoresPlugin,
                core.LowerExtensionsPlugin,
                core.CleanUpJpgAlbumArtFileNamesPlugin,
                core.DeleteEmptyDirectoriesPlugin,
            ]

            for plugin_class in plugin_classes:
                try:
                    plugin = plugin_class()
                    plugins[plugin.get_name()] = plugin
                except Exception as e:  # noqa: BLE001 - a broken plugin must not stop the others from loading
                    print(f"Failed to load local plugin {plugin_class.__name__}: {e}")

        except ImportError as e:
            print(f"Failed to import local plugins: {e}")

        return plugins

    def get_available_plugins(self) -> list[str]:
        """Get list of available plugin names.

        Returns:
            List of plugin names
        """
        return list(self.plugins.keys())

    def execute_plugins(self, directory: str) -> None:
        """Execute plugins in configured order.

        Args:
            directory: Directory to process
        """
        for plugin_name in self.config["execution_order"]:
            if plugin_name in self.plugins:
                plugin = self.plugins[plugin_name]
                plugin_config = self.config["plugin_configs"].get(plugin_name, {})
                if plugin.validate_config(plugin_config):
                    print(f"Executing plugin: {plugin_name}")
                    plugin.execute(directory, plugin_config)
            else:
                print(f"Plugin {plugin_name} not found, skipping...")

    def get_plugin_info(self, plugin_name: str) -> dict[str, Any] | None:
        """Get information about a specific plugin.

        Args:
            plugin_name: Name of plugin

        Returns:
            Dictionary with plugin info or None if not found
        """
        if plugin_name not in self.plugins:
            return None

        plugin = self.plugins[plugin_name]
        return {
            "name": plugin.get_name(),
            "description": plugin.get_description(),
            "config": self.config["plugin_configs"].get(plugin_name, {}),
        }
