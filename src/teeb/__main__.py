import argparse

from teeb.plugin_manager import PluginManager


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("-d", "--dir", help="dir to organise")
    parser.add_argument("-c", "--config", help="config file path", default=None)
    args = parser.parse_args()
    directory = args.dir

    plugin_manager = PluginManager(args.config)
    plugin_manager.execute_plugins(directory)
