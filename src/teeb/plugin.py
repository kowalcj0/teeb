"""Base plugin class for Teeb plugins."""

from abc import ABC, abstractmethod
from typing import Dict, Any


class TeebPlugin(ABC):
    """Base class for all Teeb plugins."""

    @abstractmethod
    def execute(self, directory: str, config: Dict[str, Any]) -> None:
        """Execute the plugin action.

        Args:
            directory: Directory to process
            config: Plugin configuration
        """
        pass

    @abstractmethod
    def get_name(self) -> str:
        """Get plugin name."""
        pass

    def get_description(self) -> str:
        """Get plugin description."""
        return ""

    def validate_config(self, config: Dict[str, Any]) -> bool:
        """Validate plugin configuration.

        Args:
            config: Plugin configuration to validate

        Returns:
            True if config is valid, False otherwise
        """
        return True
