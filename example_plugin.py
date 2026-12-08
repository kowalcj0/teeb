"""Example plugin demonstrating how to create custom Teeb plugins."""

from typing import Dict, Any
from teeb.plugin import TeebPlugin


class ExamplePlugin(TeebPlugin):
    """Example plugin that demonstrates the plugin interface."""

    def get_name(self) -> str:
        return "example_plugin"

    def get_description(self) -> str:
        return "Example plugin that demonstrates how to create custom plugins"

    def execute(self, directory: str, config: Dict[str, Any]) -> None:
        """Execute the example plugin.

        Args:
            directory: Directory to process
            config: Plugin configuration
        """
        print(f"Example plugin is processing directory: {directory}")

        # Plugin configuration can be accessed like this:
        if config.get("verbose", False):
            print("Verbose mode enabled!")

        # Here you would implement your plugin logic
        # For example:
        # - Manipulate file names
        # - Modify directory structure
        # - Process ID3 tags
        # - Execute shell commands safely

        print("Example plugin completed successfully!")

    def validate_config(self, config: Dict[str, Any]) -> bool:
        """Validate plugin configuration.

        Args:
            config: Plugin configuration to validate

        Returns:
            True if config is valid, False otherwise
        """
        # Example validation: check if required parameters are present
        # if 'required_param' not in config:
        #     print("Error: 'required_param' is missing from plugin configuration")
        #     return False

        return True


# To use this plugin, you would:
# 1. Create a Python package with this plugin
# 2. Add an entry point in your setup.py/setup.cfg:
#    [options.entry_points]
#    teeb.plugins =
#        example = your_package.module:ExamplePlugin
# 3. Install your package: pip install your-package
# 4. Add the plugin to your config.yaml execution order

if __name__ == "__main__":
    # Test the plugin
    plugin = ExamplePlugin()
    print(f"Plugin name: {plugin.get_name()}")
    print(f"Plugin description: {plugin.get_description()}")

    # Test execution
    plugin.execute("/tmp", {"verbose": True})
