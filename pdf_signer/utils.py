#! /usr/bin/env python3
"""Utils module"""

import os
import configparser

# get_config function
def get_config(config_file, defaults):
    """Get config from config file and override defaults"""

    # read config
    cfg = configparser.ConfigParser()
    cfg.read(config_file)

    # clone defaults
    c = defaults.copy()

    # override defauls
    for key in defaults.keys():
        if isinstance(defaults[key], bool):
            c[key] = cfg.getboolean('defaults', key, fallback=defaults[key])
        elif isinstance(defaults[key], int):
            c[key] = cfg.getint('defaults', key, fallback=defaults[key])
        elif isinstance(defaults[key], float):
            c[key] = cfg.getfloat('defaults', key, fallback=defaults[key])
        else:
            c[key] = cfg.get('defaults', key, fallback=defaults[key])

    # retrun
    return c

# get_dirs_with_settings function
def get_dirs_with_settings(current_dir, settings_filename):
    """
    Scan all immediate subdirectories of the current working directory
    and print the names of those that contain a file named 'settings.ini'.
    """
    dirs = []
    for name in os.listdir(current_dir):
        path = os.path.join(current_dir, name)
        if os.path.isdir(path):
            settings_file = os.path.join(path, settings_filename)
            if os.path.isfile(settings_file):
                dirs.append(path)
    return dirs
