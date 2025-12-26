#!/bin/bash
# STORMY ARCH Terminal Customizer
# Created by DeemZetz
# Custom terminal dengan ASCII art dan info system

# Fungsi untuk clear screen dan setup
clear_terminal() {
    clear
    echo -e "\e[1;36m"
    cat << "EOF"
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⣤⣤⣤⣶⣤⣤⣀⣀⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⢀⣴⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣶⣤⣀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⢀⣾⣿⣿⣿⣿⣿⡿⠋⠉⠛⠛⠛⠿⣿⠿⠿⢿⣿⣷⣤⠀⠀⠀
⠀⠀⠀⠀⢠⣿⣿⣿⣿⣿⣿⠏⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠹⣿⣿⣷⠀⠀
⠀⠀⠀⢠⣿⣿⣿⣿⣿⣿⠃⠀⠀⢠⣤⣶⣶⣦⣄⠀⠀⠀⠀⠀⢻⣿⣿⣆⠀
⠀⠀⢀⣾⣿⣿⣿⣿⣿⡿⠀⠀⠀⠘⣿⣿⣿⣿⣿⡇⠀⠀⠀⠀⢸⣿⣿⣿⡆
⠀⠀⣾⣿⣿⣿⣿⣿⣿⡇⠀⠀⠀⠀⠈⠉⠉⠉⠁⠀⠀⠀⠀⠀⢸⣿⣿⣿⡇
⠀⢰⣿⣿⣿⣿⣿⣿⣿⡇⠀⠀⠀⣤⣤⣤⣤⣤⣤⣤⣤⣤⠀⠀⢸⣿⣿⣿⡇
⠀⢸⣿⣿⣿⣿⣿⣿⣿⡇⠀⠀⠀⣿⣿⣿⣿⣿⣿⣿⣿⣿⠀⠀⢸⣿⣿⣿⡇
⠀⢸⣿⣿⣿⣿⣿⣿⣿⡇⠀⠀⠀⠛⠛⠛⠛⠛⠛⠛⠛⠛⠀⠀⢸⣿⣿⣿⡇
⠀⠸⣿⣿⣿⣿⣿⣿⣿⣷⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⣿⣿⣿⣿⠃
⠀⠀⠙⠿⣿⣿⣿⣿⣿⣿⣿⣷⣤⣀⡀⠀⠀⠀⠀⢀⣀⣤⣾⣿⣿⣿⡿⠋⠀
⠀⠀⠀⠀⠈⠙⠻⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⠛⠉⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠈⠉⠉⠙⠛⠛⠿⠿⠿⠿⠟⠛⠋⠉⠉⠀⠀⠀⠀⠀⠀
EOF
    echo -e "\e[0m"
}

# Fungsi untuk menampilkan system info
system_info() {
    echo -e "\e[1;34m╔════════════════════════════════════════════════════════════════╗\e[0m"
    echo -e "\e[1;34m║                     SYSTEM INFORMATION                         ║\e[0m"
    echo -e "\e[1;34m╚════════════════════════════════════════════════════════════════╝\e[0m"
    
    # OS Info
    if [ -f /etc/os-release ]; then
        . /etc/os-release
        echo -e "\e[1;32m• OS:\e[0m \e[1;33m$PRETTY_NAME\e[0m"
    elif type lsb_release >/dev/null 2>&1; then
        echo -e "\e[1;32m• OS:\e[0m \e[1;33m$(lsb_release -d | cut -f2)\e[0m"
    else
        echo -e "\e[1;32m• OS:\e[0m \e[1;33m$(uname -s)\e[0m"
    fi
    
    # Kernel
    echo -e "\e[1;32m• Kernel:\e[0m \e[1;33m$(uname -r)\e[0m"
    
    # Uptime
    uptime_info=$(uptime -p | sed 's/up //')
    echo -e "\e[1;32m• Uptime:\e[0m \e[1;33m$uptime_info\e[0m"
    
    # Shell
    echo -e "\e[1;32m• Shell:\e[0m \e[1;33m$SHELL\e[0m"
    
    # CPU
    cpu_info=$(lscpu | grep "Model name" | cut -d':' -f2 | xargs)
    [ -z "$cpu_info" ] && cpu_info=$(cat /proc/cpuinfo | grep "model name" | head -1 | cut -d':' -f2 | xargs)
    echo -e "\e[1;32m• CPU:\e[0m \e[1;33m$cpu_info\e[0m"
    
    # Memory
    mem_total=$(free -h | grep Mem | awk '{print $2}')
    mem_used=$(free -h | grep Mem | awk '{print $3}')
    echo -e "\e[1;32m• Memory:\e[0m \e[1;33m$mem_used / $mem_total\e[0m"
    
    # Disk
    disk_usage=$(df -h / | tail -1 | awk '{print $4 " free of " $2}')
    echo -e "\e[1;32m• Disk:\e[0m \e[1;33m$disk_usage\e[0m"
    
    # Network IP
    ip_info=$(hostname -I | awk '{print $1}' | head -1)
    [ -z "$ip_info" ] && ip_info="Not connected"
    echo -e "\e[1;32m• IP:\e[0m \e[1;33m$ip_info\e[0m"
    
    echo -e "\e[1;34m══════════════════════════════════════════════════════════════════\e[0m"
}

# Fungsi untuk custom prompt
custom_prompt() {
    # Warna untuk prompt
    local RED='\[\e[1;31m\]'
    local GREEN='\[\e[1;32m\]'
    local YELLOW='\[\e[1;33m\]'
    local BLUE='\[\e[1;34m\]'
    local MAGENTA='\[\e[1;35m\]'
    local CYAN='\[\e[1;36m\]'
    local WHITE='\[\e[1;37m\]'
    local RESET='\[\e[0m\]'
    
    # Dapatkan username dan hostname
    local USERNAME=$(whoami)
    local HOSTNAME=$(hostname)
    
    # Waktu sekarang dengan format menarik
    local TIME=$(date +"%H:%M:%S")
    
    # Direktori saat ini (shortened)
    local DIR='\w'
    
    # Git branch jika ada
    local GIT_BRANCH=''
    if git status &>/dev/null; then
        GIT_BRANCH=" $(git branch 2>/dev/null | grep '^*' | colrm 1 2)"
    fi
    
    # Set PS1 dengan format yang diminta
    PS1="\n${CYAN}╭───── ( ${MAGENTA}DeemZetz${CYAN} )${RESET}\n${CYAN}╰───→ ${GREEN}(${HOSTNAME})@${USERNAME}${RESET} ${YELLOW}[${TIME}]${RESET}\n${BLUE}❯${RESET} "
    
    # Untuk root user, ubah warna menjadi merah
    if [[ ${EUID} == 0 ]]; then
        PS1="\n${RED}╭───── ( ${MAGENTA}DeemZetz${RED} )${RESET}\n${RED}╰───→ ${RED}(${HOSTNAME})@${USERNAME}${RESET} ${YELLOW}[${TIME}]${RESET}\n${RED}#${RESET} "
    fi
}

# Fungsi untuk menampilkan quote acak
random_quote() {
    local quotes=(
        "The only way to do great work is to love what you do. - Steve Jobs"
        "Stay hungry, stay foolish. - Steve Jobs"
        "Your time is limited, so don't waste it living someone else's life. - Steve Jobs"
        "Innovation distinguishes between a leader and a follower. - Steve Jobs"
        "The future belongs to those who believe in the beauty of their dreams. - Eleanor Roosevelt"
        "Do one thing every day that scares you. - Eleanor Roosevelt"
        "It does not matter how slowly you go as long as you do not stop. - Confucius"
        "Our greatest glory is not in never falling, but in rising every time we fall. - Confucius"
        "The journey of a thousand miles begins with one step. - Lao Tzu"
        "Knowing others is intelligence; knowing yourself is true wisdom. - Lao Tzu"
    )
    
    local random_index=$((RANDOM % ${#quotes[@]}))
    echo -e "\e[1;35m\"${quotes[$random_index]}\"\e[0m"
}

# Fungsi untuk weather info (jika ada curl)
weather_info() {
    if command -v curl &> /dev/null; then
        local weather=$(curl -s "wttr.in/?format=%c+%t+%w" 2>/dev/null)
        if [ ! -z "$weather" ]; then
            echo -e "\e[1;36m• Weather:\e[0m \e[1;33m$weather\e[0m"
        fi
    fi
}

# Fungsi untuk menampilkan semua pada login
stormy_arch_login() {
    # Clear terminal
    clear_terminal
    
    # Tampilkan ASCII art dari URL (jika curl ada)
    if command -v curl &> /dev/null; then
        echo -e "\e[1;36m"
        curl -s "https://files.catbox.moe/nuih5c.jpeg" 2>/dev/null || echo -e "ASCII Art Loaded"
        echo -e "\e[0m"
    else
        echo -e "\e[1;36m"
        echo "  ╔══════════════════════════════════════════════════════╗"
        echo "  ║                 STORMY ARCH TERMINAL                 ║"
        echo "  ║                 Customized by DeemZetz               ║"
        echo "  ╚══════════════════════════════════════════════════════╝"
        echo -e "\e[0m"
    fi
    
    echo ""
    system_info
    echo ""
    
    # Tampilkan quote acak
    echo -e "\e[1;34m╔════════════════════════════════════════════════════════════════╗\e[0m"
    echo -e "\e[1;34m║                        DAILY QUOTE                            ║\e[0m"
    echo -e "\e[1;34m╚════════════════════════════════════════════════════════════════╝\e[0m"
    random_quote
    echo ""
    
    # Tampilkan calendar
    echo -e "\e[1;34m╔════════════════════════════════════════════════════════════════╗\e[0m"
    echo -e "\e[1;34m║                          CALENDAR                             ║\e[0m"
    echo -e "\e[1;34m╚════════════════════════════════════════════════════════════════╝\e[0m"
    echo -e "\e[1;33m"
    cal -3
    echo -e "\e[0m"
    
    echo -e "\e[1;32mType 'stormy' to show this info again, 'clear' to clear screen.\e[0m"
    echo ""
}

# Alias untuk stormy command
alias stormy='stormy_arch_login'

# Set custom prompt setiap kali shell baru dimulai
PROMPT_COMMAND=custom_prompt

# Untuk login shell (interactive non-login)
if [[ $- == *i* ]]; then
    stormy_arch_login
fi

# Warna untuk ls
export LS_COLORS='di=1;36:ln=1;35:so=1;32:pi=1;33:ex=1;31:bd=34;46:cd=34;43:su=30;41:sg=30;46:tw=30;42:ow=30;43'

# Alias untuk utilities
alias ll='ls -la --color=auto'
alias la='ls -A --color=auto'
alias l='ls -CF --color=auto'
alias cls='clear'
alias update='sudo pacman -Syu'
alias search='sudo pacman -Ss'
alias install='sudo pacman -S'
alias remove='sudo pacman -Rns'
alias clean='sudo pacman -Sc'
alias aur='yay -S'
alias gitlog='git log --oneline --graph --all --decorate'
alias weather='curl wttr.in'
alias myip='curl ifconfig.me'

# Fungsi helper tambahan
extract() {
    if [ -f "$1" ]; then
        case "$1" in
            *.tar.bz2)   tar xvjf "$1"     ;;
            *.tar.gz)    tar xvzf "$1"     ;;
            *.bz2)       bunzip2 "$1"      ;;
            *.rar)       unrar x "$1"      ;;
            *.gz)        gunzip "$1"       ;;
            *.tar)       tar xvf "$1"      ;;
            *.tbz2)      tar xvjf "$1"     ;;
            *.tgz)       tar xvzf "$1"     ;;
            *.zip)       unzip "$1"        ;;
            *.Z)         uncompress "$1"   ;;
            *.7z)        7z x "$1"         ;;
            *)           echo "Don't know how to extract '$1'..." ;;
        esac
    else
        echo "'$1' is not a valid file!"
    fi
}

# History settings
export HISTSIZE=10000
export HISTFILESIZE=20000
export HISTCONTROL=ignoreboth:erasedups
shopt -s histappend

# Auto-completion
if [ -f /etc/bash_completion ]; then
    . /etc/bash_completion
fi

# Welcome message untuk setiap new terminal
echo -e "\e[1;36m┌─────────────────────────────────────────────────────────────┐"
echo -e "│              Welcome to \e[1;35mSTORMY ARCH\e[1;36m Terminal!              │"
echo -e "│               Customized by: \e[1;33mDeemZetz\e[1;36m                    │"
echo -e "└─────────────────────────────────────────────────────────────┘\e[0m"