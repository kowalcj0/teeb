"""Base plugin class for Teeb plugins."""

from abc import ABC, abstractmethod
from typing import Any


class TeebPlugin(ABC):
    """Base class for all Teeb plugins."""

    @abstractmethod
    def execute(self, directory: str, config: dict[str, Any]) -> None:
        """Execute the plugin action.

        Args:
            directory: Directory to process
            config: Plugin configuration
        """

    @abstractmethod
    def get_name(self) -> str:
        """Get plugin name."""

    def get_description(self) -> str:
        """Get plugin description."""
        return ""

    def validate_config(self, config: dict[str, Any]) -> bool:
        """Validate plugin configuration.

        Args:
            config: Plugin configuration to validate

        Returns:
            True if config is valid, False otherwise
        """
        return True
