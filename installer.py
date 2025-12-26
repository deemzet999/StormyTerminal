#!/usr/bin/env python3
"""
STORMY ARCH TERMINAL INSTALLER
Python Auto-Installer untuk Linux/Arch/Termux
By DeemZetz
"""

import os
import sys
import platform
import subprocess
import urllib.request
import shutil
import time
from pathlib import Path

class Colors:
    RED = '\033[1;31m'
    GREEN = '\033[1;32m'
    YELLOW = '\033[1;33m'
    BLUE = '\033[1;34m'
    MAGENTA = '\033[1;35m'
    CYAN = '\033[1;36m'
    WHITE = '\033[1;37m'
    RESET = '\033[0m'

class StormyInstaller:
    def __init__(self):
        self.colors = Colors()
        self.home = str(Path.home())
        self.install_dir = os.path.join(self.home, ".stormy_arch")
        self.script_file = os.path.join(self.home, ".stormy_arch.py")
        self.bashrc_file = os.path.join(self.home, ".bashrc")
        
    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def print_banner(self):
        banner = f"""
{self.colors.CYAN}
╔══════════════════════════════════════════════════════╗
║          STORMY ARCH TERMINAL INSTALLER              ║
║              PYTHON EDITION - DeemZetz               ║
╚══════════════════════════════════════════════════════╝
{self.colors.RESET}
"""
        print(banner)
    
    def detect_os(self):
        """Detect operating system"""
        system = platform.system().lower()
        
        if 'termux' in self.home or 'com.termux' in self.home:
            return 'termux'
        elif 'android' in system or 'linux' in system:
            # Check for specific distros
            try:
                with open('/etc/os-release', 'r') as f:
                    content = f.read().lower()
                    if 'arch' in content:
                        return 'arch'
                    elif 'ubuntu' in content or 'debian' in content:
                        return 'debian'
                    elif 'fedora' in content:
                        return 'fedora'
            except:
                pass
            return 'linux'
        else:
            return 'unknown'
    
    def install_dependencies(self, os_type):
        """Install necessary dependencies"""
        print(f"{self.colors.YELLOW}[+] Installing dependencies...{self.colors.RESET}")
        
        if os_type == 'termux':
            commands = [
                ['pkg', 'update', '-y'],
                ['pkg', 'upgrade', '-y'],
                ['pkg', 'install', 'python', 'curl', 'git', '-y']
            ]
        elif os_type == 'arch':
            commands = [
                ['sudo', 'pacman', '-Sy', '--noconfirm'],
                ['sudo', 'pacman', '-S', '--noconfirm', 'python', 'curl', 'git']
            ]
        elif os_type == 'debian':
            commands = [
                ['sudo', 'apt', 'update', '-y'],
                ['sudo', 'apt', 'upgrade', '-y'],
                ['sudo', 'apt', 'install', '-y', 'python3', 'curl', 'git']
            ]
        else:
            print(f"{self.colors.RED}[!] Unknown OS, install dependencies manually{self.colors.RESET}")
            return False
        
        for cmd in commands:
            try:
                subprocess.run(cmd, check=True)
            except subprocess.CalledProcessError:
                print(f"{self.colors.RED}[!] Failed to run: {' '.join(cmd)}{self.colors.RESET}")
                continue
        
        return True
    
    def create_stormy_script(self):
        """Create the main Stormy Arch Python script"""
        script_content = '''#!/usr/bin/env python3
"""
STORMY ARCH TERMINAL - Main Script
"""

import os
import sys
import platform
import subprocess
import datetime
import random
import socket
import getpass
from pathlib import Path

class StormyColors:
    RED = '\\033[1;31m'
    GREEN = '\\033[1;32m'
    YELLOW = '\\033[1;33m'
    BLUE = '\\033[1;34m'
    MAGENTA = '\\033[1;35m'
    CYAN = '\\033[1;36m'
    WHITE = '\\033[1;37m'
    RESET = '\\033[0m'

class StormyTerminal:
    def __init__(self):
        self.colors = StormyColors()
        self.user = getpass.getuser()
        self.hostname = socket.gethostname()
        self.home = str(Path.home())
        
        # Setup aliases
        self.setup_aliases()
    
    def clear(self):
        """Clear terminal"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def banner(self):
        """Display cool banner"""
        print(f"""{self.colors.CYAN}
╔══════════════════════════════════════════════════════╗
║               STORMY ARCH TERMINAL                   ║
║                 by DeemZetz                          ║
╚══════════════════════════════════════════════════════╝
{self.colors.RESET}""")
    
    def get_info(self):
        """Get system information"""
        info = {}
        info['user'] = self.user
        info['host'] = self.hostname
        info['time'] = datetime.datetime.now().strftime("%H:%M:%S")
        info['date'] = datetime.datetime.now().strftime("%Y-%m-%d")
        
        # Get OS info
        if hasattr(platform, 'linux_distribution'):
            info['os'] = platform.linux_distribution()[0]
        else:
            info['os'] = platform.system()
        
        # Get IP
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.connect(("8.8.8.8", 80))
            info['ip'] = s.getsockname()[0]
            s.close()
        except:
            info['ip'] = "Not Connected"
        
        return info
    
    def show_info(self):
        """Display system information"""
        info = self.get_info()
        
        print(f"{self.colors.GREEN}╔══════════════════════════════════════════════════════╗{self.colors.RESET}")
        print(f"{self.colors.GREEN}║               SYSTEM INFORMATION                     ║{self.colors.RESET}")
        print(f"{self.colors.GREEN}╚══════════════════════════════════════════════════════╝{self.colors.RESET}")
        print()
        
        for key, value in info.items():
            print(f"{self.colors.YELLOW}• {key.title():<10}:{self.colors.RESET} {self.colors.WHITE}{value}{self.colors.RESET}")
        
        print()
    
    def setup_aliases(self):
        """Setup command aliases"""
        # These will be available as methods
        self.commands = {
            'clear': self.clear,
            'info': self.show_info,
            'banner': self.banner,
            'ip': self.get_ip,
            'time': self.get_time
        }
    
    def get_ip(self):
        """Get IP address"""
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.connect(("8.8.8.8", 80))
            ip = s.getsockname()[0]
            s.close()
            print(f"{self.colors.GREEN}IP Address:{self.colors.RESET} {ip}")
        except:
            print(f"{self.colors.RED}Cannot get IP{self.colors.RESET}")
    
    def get_time(self):
        """Get current time"""
        now = datetime.datetime.now()
        print(f"{self.colors.GREEN}Current Time:{self.colors.RESET} {now.strftime('%H:%M:%S')}")
        print(f"{self.colors.GREEN}Current Date:{self.colors.RESET} {now.strftime('%Y-%m-%d')}")
    
    def custom_prompt(self):
        """Generate custom prompt"""
        time_now = datetime.datetime.now().strftime("%H:%M:%S")
        return f"\\n{self.colors.CYAN}╭───── ( {self.colors.MAGENTA}DeemZetz{self.colors.CYAN} ){self.colors.RESET}\\n{self.colors.CYAN}╰───→ {self.colors.GREEN}({self.hostname})@{self.user}{self.colors.RESET} {self.colors.YELLOW}[{time_now}]{self.colors.RESET}\\n{self.colors.BLUE}❯{self.colors.RESET} "
    
    def run_command(self, cmd):
        """Run a stormy command"""
        if cmd in self.commands:
            self.commands[cmd]()
        else:
            print(f"{self.colors.RED}Unknown command: {cmd}{self.colors.RESET}")
            print(f"{self.colors.YELLOW}Available commands: {', '.join(self.commands.keys())}{self.colors.RESET}")

# Main execution
if __name__ == "__main__":
    stormy = StormyTerminal()
    
    # If arguments passed, run command
    if len(sys.argv) > 1:
        stormy.run_command(sys.argv[1])
    else:
        # Display on terminal start
        stormy.clear()
        stormy.banner()
        stormy.show_info()
        
        # Show help
        print(f"{self.colors.YELLOW}Usage: stormy [command]{self.colors.RESET}")
        print(f"{self.colors.YELLOW}Commands: clear, info, banner, ip, time{self.colors.RESET}")
        print()

# This part is for bash integration
if __name__ != "__main__":
    # Create stormy object for bash functions
    stormy_obj = StormyTerminal()
    
    # Function to call from bash
    def stormy_bash():
        stormy_obj.clear()
        stormy_obj.banner()
        stormy_obj.show_info()
    
    # Export prompt
    if 'PS1' in os.environ:
        os.environ['PS1'] = stormy_obj.custom_prompt()
'''
        
        try:
            with open(self.script_file, 'w') as f:
                f.write(script_content)
            
            # Make executable
            os.chmod(self.script_file, 0o755)
            print(f"{self.colors.GREEN}[✓] Main script created: {self.script_file}{self.colors.RESET}")
            return True
        except Exception as e:
            print(f"{self.colors.RED}[!] Failed to create script: {e}{self.colors.RESET}")
            return False
    
    def create_bash_wrapper(self):
        """Create bash wrapper script"""
        wrapper_content = '''#!/bin/bash
# Stormy Arch Bash Wrapper

# Source this file in your .bashrc

# Main stormy function
stormy() {
    if [ "$1" = "help" ] || [ "$1" = "-h" ] || [ "$1" = "--help" ]; then
        echo "Stormy Arch Terminal Commands:"
        echo "  stormy          - Show system info"
        echo "  stormy clear    - Clear screen"
        echo "  stormy info     - Show system info"
        echo "  stormy ip       - Show IP address"
        echo "  stormy time     - Show current time"
        echo "  stormy update   - Update stormy"
        echo "  stormy help     - Show this help"
    elif [ "$1" = "update" ]; then
        echo "Updating Stormy Arch..."
        python3 ~/.stormy_arch.py --update
    elif [ -z "$1" ]; then
        python3 ~/.stormy_arch.py
    else
        python3 ~/.stormy_arch.py "$1"
    fi
}

# Alias for quick commands
alias cls='stormy clear'
alias myip='stormy ip'
alias systime='stormy time'

# Custom prompt function
stormy_prompt() {
    # This function sets up the custom prompt
    # It's called from PROMPT_COMMAND
    PS1="\\n\\[\\033[1;36m\\]╭───── ( \\[\\033[1;35m\\]DeemZetz\\[\\033[1;36m\\] )\\[\\033[0m\\]\\n\\[\\033[1;36m\\]╰───→ \\[\\033[1;32m\\]($(hostname))@$(whoami)\\[\\033[0m\\] \\[\\033[1;33m\\][$(date +%H:%M:%S)]\\[\\033[0m\\]\\n\\[\\033[1;34m\\]❯\\[\\033[0m\\] "
    
    # For root user, change color to red
    if [ "$EUID" -eq 0 ]; then
        PS1="\\n\\[\\033[1;31m\\]╭───── ( \\[\\033[1;35m\\]DeemZetz\\[\\033[1;31m\\] )\\[\\033[0m\\]\\n\\[\\033[1;31m\\]╰───→ \\[\\033[1;31m\\]($(hostname))@$(whoami)\\[\\033[0m\\] \\[\\033[1;33m\\][$(date +%H:%M:%S)]\\[\\033[0m\\]\\n\\[\\033[1;31m\\]#\\[\\033[0m\\] "
    fi
}

# Set custom prompt
PROMPT_COMMAND=stormy_prompt

# Display welcome message on terminal start
echo -e "\\033[1;36m┌─────────────────────────────────────────────────────────────┐"
echo -e "│              Welcome to \\033[1;35mSTORMY ARCH\\033[1;36m Terminal!              │"
echo -e "│               Type 'stormy help' for commands                    │"
echo -e "└─────────────────────────────────────────────────────────────┘\\033[0m"
'''
        
        wrapper_file = os.path.join(self.home, ".stormy_wrapper.sh")
        try:
            with open(wrapper_file, 'w') as f:
                f.write(wrapper_content)
            
            os.chmod(wrapper_file, 0o755)
            print(f"{self.colors.GREEN}[✓] Bash wrapper created: {wrapper_file}{self.colors.RESET}")
            return wrapper_file
        except Exception as e:
            print(f"{self.colors.RED}[!] Failed to create wrapper: {e}{self.colors.RESET}")
            return None
    
    def backup_bashrc(self):
        """Backup existing .bashrc"""
        if os.path.exists(self.bashrc_file):
            backup_file = f"{self.bashrc_file}.backup.{int(time.time())}"
            try:
                shutil.copy2(self.bashrc_file, backup_file)
                print(f"{self.colors.GREEN}[✓] Backup created: {backup_file}{self.colors.RESET}")
                return True
            except:
                print(f"{self.colors.YELLOW}[!] Could not backup .bashrc{self.colors.RESET}")
                return False
        return True
    
    def update_bashrc(self, wrapper_file):
        """Update .bashrc to include stormy"""
        if not wrapper_file:
            return False
        
        # Check if already installed
        with open(self.bashrc_file, 'r') as f:
            content = f.read()
        
        if 'STORMY ARCH' in content:
            print(f"{self.colors.YELLOW}[!] Stormy Arch already installed in .bashrc{self.colors.RESET}")
            return True
        
        # Add to .bashrc
        try:
            with open(self.bashrc_file, 'a') as f:
                f.write(f"\n\n# ============================================\n")
                f.write(f"# STORMY ARCH TERMINAL CUSTOMIZATION\n")
                f.write(f"# ============================================\n")
                f.write(f"if [ -f {wrapper_file} ]; then\n")
                f.write(f"    source {wrapper_file}\n")
                f.write(f"fi\n")
                f.write(f"# ============================================\n")
            
            print(f"{self.colors.GREEN}[✓] Updated .bashrc{self.colors.RESET}")
            return True
        except Exception as e:
            print(f"{self.colors.RED}[!] Failed to update .bashrc: {e}{self.colors.RESET}")
            return False
    
    def test_installation(self):
        """Test if installation works"""
        print(f"{self.colors.YELLOW}[+] Testing installation...{self.colors.RESET}")
        
        # Test Python script
        try:
            result = subprocess.run([sys.executable, self.script_file, 'ip'], 
                                  capture_output=True, text=True)
            if result.returncode == 0:
                print(f"{self.colors.GREEN}[✓] Python script works{self.colors.RESET}")
            else:
                print(f"{self.colors.RED}[!] Python script test failed{self.colors.RESET}")
        except:
            print(f"{self.colors.RED}[!] Cannot test Python script{self.colors.RESET}")
        
        print(f"{self.colors.GREEN}[✓] Installation complete!{self.colors.RESET}")
    
    def show_post_install(self):
        """Show post-installation instructions"""
        print(f"\n{self.colors.CYAN}╔══════════════════════════════════════════════════════╗{self.colors.RESET}")
        print(f"{self.colors.CYAN}║          INSTALLATION COMPLETE!                       ║{self.colors.RESET}")
        print(f"{self.colors.CYAN}╚══════════════════════════════════════════════════════╝{self.colors.RESET}")
        
        print(f"\n{self.colors.GREEN}🎉 Stormy Arch Terminal berhasil diinstall!{self.colors.RESET}")
        print(f"\n{self.colors.YELLOW}Langkah selanjutnya:{self.colors.RESET}")
        print(f"  1. Tutup dan buka terminal baru")
        print(f"  2. Atau ketik: {self.colors.CYAN}source ~/.bashrc{self.colors.RESET}")
        print(f"  3. Ketik {self.colors.CYAN}stormy{self.colors.RESET} untuk menampilkan info")
        
        print(f"\n{self.colors.YELLOW}Perintah yang tersedia:{self.colors.RESET}")
        print(f"  • {self.colors.GREEN}stormy{self.colors.RESET}       - Tampilkan system info")
        print(f"  • {self.colors.GREEN}stormy clear{self.colors.RESET}  - Clear screen")
        print(f"  • {self.colors.GREEN}stormy ip{self.colors.RESET}     - Cek IP address")
        print(f"  • {self.colors.GREEN}stormy time{self.colors.RESET}   - Cek waktu")
        print(f"  • {self.colors.GREEN}stormy help{self.colors.RESET}   - Tampilkan bantuan")
        print(f"  • {self.colors.GREEN}cls{self.colors.RESET}         - Alias untuk clear")
        print(f"  • {self.colors.GREEN}myip{self.colors.RESET}        - Alias untuk cek IP")
        
        print(f"\n{self.colors.YELLOW}File yang dibuat:{self.colors.RESET}")
        print(f"  • {self.colors.CYAN}{self.script_file}{self.colors.RESET}")
        print(f"  • {self.colors.CYAN}{self.home}/.stormy_wrapper.sh{self.colors.RESET}")
        print(f"  • {self.colors.CYAN}{self.bashrc_file}.backup.*{self.colors.RESET}")
    
    def install(self):
        """Main installation method"""
        self.clear_screen()
        self.print_banner()
        
        print(f"{self.colors.YELLOW}[+] Detecting OS...{self.colors.RESET}")
        os_type = self.detect_os()
        print(f"{self.colors.GREEN}[✓] OS Detected: {os_type}{self.colors.RESET}")
        
        # Install dependencies
        if not self.install_dependencies(os_type):
            print(f"{self.colors.YELLOW}[!] Skipping dependency installation{self.colors.RESET}")
        
        # Create main script
        print(f"{self.colors.YELLOW}[+] Creating Stormy Arch script...{self.colors.RESET}")
        if not self.create_stormy_script():
            print(f"{self.colors.RED}[!] Installation failed!{self.colors.RESET}")
            return False
        
        # Create bash wrapper
        print(f"{self.colors.YELLOW}[+] Creating bash wrapper...{self.colors.RESET}")
        wrapper_file = self.create_bash_wrapper()
        if not wrapper_file:
            print(f"{self.colors.RED}[!] Failed to create wrapper{self.colors.RESET}")
            return False
        
        # Backup .bashrc
        print(f"{self.colors.YELLOW}[+] Backing up .bashrc...{self.colors.RESET}")
        self.backup_bashrc()
        
        # Update .bashrc
        print(f"{self.colors.YELLOW}[+] Updating .bashrc...{self.colors.RESET}")
        if not self.update_bashrc(wrapper_file):
            print(f"{self.colors.RED}[!] Failed to update .bashrc{self.colors.RESET}")
            return False
        
        # Test installation
        self.test_installation()
        
        # Show post-install instructions
        self.show_post_install()
        
        return True

def main():
    """Main function"""
    installer = StormyInstaller()
    
    # Check for command line arguments
    if len(sys.argv) > 1:
        if sys.argv[1] in ['-h', '--help']:
            print(f"{installer.colors.CYAN}Usage:{installer.colors.RESET}")
            print("  python3 stormy_installer.py      # Install Stormy Arch")
            print("  python3 stormy_installer.py -h   # Show this help")
            return
        
        elif sys.argv[1] == '--uninstall':
            print(f"{installer.colors.RED}Uninstall feature not implemented yet{installer.colors.RESET}")
            print(f"Manual uninstall: Remove lines from ~/.bashrc containing 'STORMY ARCH'")
            return
    
    # Start installation
    try:
        success = installer.install()
        if success:
            sys.exit(0)
        else:
            sys.exit(1)
    except KeyboardInterrupt:
        print(f"\n{installer.colors.RED}[!] Installation cancelled by user{installer.colors.RESET}")
        sys.exit(1)
    except Exception as e:
        print(f"\n{installer.colors.RED}[!] Installation failed: {e}{installer.colors.RESET}")
        sys.exit(1)

if __name__ == "__main__":
    main()