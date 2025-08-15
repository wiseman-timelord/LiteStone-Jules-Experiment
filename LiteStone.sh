#!/bin/bash

while true; do
    clear
    echo "==============================="
    echo "  LiteStone Tree Document Editor"
    echo "==============================="
    echo "1. Run Installer"
    echo "2. Run Program"
    echo "3. Exit"
    echo "==============================="
    read -p "Enter your choice [1-3]: " choice

    case $choice in
        1)
            echo "Running installer..."
            if command -v python3 &> /dev/null
            then
                python3 installer.py -linux
            else
                echo "python3 is not installed. Please install Python 3.11+ and try again."
            fi
            read -p "Press Enter to return to the menu..."
            ;;
        2)
            if [ -f "venv/bin/activate" ]; then
                echo "Activating virtual environment and starting program..."
                source venv/bin/activate
                python3 launcher.py -linux
                deactivate
                echo "Program closed. Returning to menu."
            else
                echo "Virtual environment not found. Please run the installer first (Option 1)."
            fi
            read -p "Press Enter to return to the menu..."
            ;;
        3)
            echo "Exiting."
            break
            ;;
        *)
            echo "Invalid choice. Please enter a number between 1 and 3."
            read -p "Press Enter to try again..."
            ;;
    esac
done
