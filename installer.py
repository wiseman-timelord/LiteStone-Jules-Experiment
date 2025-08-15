import os
import sys
import subprocess
import json
import argparse

def create_virtual_env(venv_dir):
    """Creates a virtual environment."""
    print(f"Creating virtual environment in {venv_dir}...")
    try:
        import venv
        venv.create(venv_dir, with_pip=True)
        print("Virtual environment created successfully.")
        return True
    except Exception as e:
        print(f"Error creating virtual environment: {e}")
        return False

def install_dependencies(venv_dir, platform):
    """Installs dependencies using pip from the virtual environment."""
    print("Installing dependencies...")
    if platform == 'windows':
        pip_executable = os.path.join(venv_dir, 'Scripts', 'pip.exe')
    else: # linux
        pip_executable = os.path.join(venv_dir, 'bin', 'pip')

    if not os.path.exists(pip_executable):
        print(f"Pip executable not found at {pip_executable}")
        return False

    try:
        subprocess.check_call([pip_executable, 'install', 'Pillow'])
        print("Dependencies installed successfully.")
        return True
    except subprocess.CalledProcessError as e:
        print(f"Error installing dependencies: {e}")
        return False

def create_project_directories(data_dir, docs_dir):
    """Creates the necessary project directories."""
    print("Creating project directories...")
    try:
        os.makedirs(data_dir, exist_ok=True)
        os.makedirs(docs_dir, exist_ok=True)
        print("Project directories created successfully.")
        return True
    except Exception as e:
        print(f"Error creating project directories: {e}")
        return False

def create_configuration_file(data_dir):
    """Creates the default configuration file."""
    print("Creating configuration file...")
    config_path = os.path.join(data_dir, 'configuration.json')
    config_data = {
        "default_font_family": "Arial",
        "default_font_size": 12,
        "window_width": 800,
        "window_height": 600
    }

    try:
        with open(config_path, 'w') as f:
            json.dump(config_data, f, indent=4)
        print(f"Configuration file created at {config_path}")
        return True
    except Exception as e:
        print(f"Error creating configuration file: {e}")
        return False

def main():
    parser = argparse.ArgumentParser(description="Installer for Tree Document Editor")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('-windows', action='store_true', help='Run installer for Windows')
    group.add_argument('-linux', action='store_true', help='Run installer for Linux')
    args = parser.parse_args()

    platform = 'windows' if args.windows else 'linux'

    print(f"Running installer for {platform}...")

    venv_dir = 'venv'
    data_dir = 'data'
    docs_dir = 'Documents'

    if not create_virtual_env(venv_dir):
        sys.exit(1)

    if not install_dependencies(venv_dir, platform):
        sys.exit(1)

    if not create_project_directories(data_dir, docs_dir):
        sys.exit(1)

    if not create_configuration_file(data_dir):
        sys.exit(1)

    print("Installation complete.")

if __name__ == "__main__":
    main()
