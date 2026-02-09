import sys
from colorama import init, Fore, Style
from orchestrator import CompanionOrchestrator
from config import Config

# Initialize colorama for cross-platform colored output
init()

def print_welcome():
    """Print welcome message and disclaimers."""
    print(f"""
{Fore.CYAN}{'='*70}
        AI MENTAL HEALTH COMPANION
        Your Personal Support Companion
{'='*70}{Style.RESET_ALL}

{Fore.YELLOW}Welcome!{Style.RESET_ALL} I'm here to listen, support, and keep you company.

{Fore.GREEN}What I can do:{Style.RESET_ALL}
✓ Listen without judgment
✓ Provide emotional support
✓ Remember our conversations
✓ Help you explore your thoughts and feelings
✓ Keep you company when you're feeling lonely

{Fore.RED}Important Disclaimers:{Style.RESET_ALL}
✗ I am NOT a licensed therapist or medical professional
✗ I cannot diagnose conditions or prescribe treatment
✗ I cannot replace professional mental health care
✗ In crisis situations, I will provide emergency resources

{Fore.CYAN}Need immediate help?{Style.RESET_ALL}
📞 Call/Text 988 (Suicide & Crisis Lifeline)
💬 Text HOME to 741741 (Crisis Text Line)

{Fore.YELLOW}Commands:{Style.RESET_ALL}
- Type your message and press Enter to chat
- Type 'stats' to see conversation statistics
- Type 'quit' or 'exit' to end the session

{Fore.CYAN}{'='*70}{Style.RESET_ALL}
""")

def print_disclaimer():
    """Print ongoing disclaimer."""
    print(f"\n{Fore.YELLOW}Remember: This is a supportive tool, not professional therapy.{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}For serious concerns, please consult a licensed mental health professional.{Style.RESET_ALL}\n")

def main():
    if not Config.ANTHROPIC_API_KEY:
        print(f"{Fore.RED}ERROR: ANTHROPIC_API_KEY not found!{Style.RESET_ALL}")
        print(f"Please set your API key in the .env file")
        print(f"Copy .env.example to .env and add your key")
        sys.exit(1)

    print_welcome()

    try:
        orchestrator = CompanionOrchestrator()
    except Exception as e:
        print(f"{Fore.RED}Error initializing system: {e}{Style.RESET_ALL}")
        sys.exit(1)

    print(f"\n{Fore.GREEN}I'm ready to chat! How are you doing today?{Style.RESET_ALL}\n")

    while True:
        try:
            user_input = input(f"{Fore.BLUE}You: {Style.RESET_ALL}").strip()

            if user_input.lower() in ['quit', 'exit', 'bye']:
                print(f"\n{Fore.CYAN}Take care! I'm here whenever you need to talk.{Style.RESET_ALL}")
                print(f"{Fore.CYAN}Remember: You're not alone, and support is always available.{Style.RESET_ALL}\n")
                break

            if not user_input:
                continue

            print(f"\n{Fore.YELLOW}Companion: {Style.RESET_ALL}", end="", flush=True)
            response = orchestrator.process_message(user_input)
            print(response)
            print()

        except KeyboardInterrupt:
            print(f"\n\n{Fore.CYAN}Session interrupted. Take care!{Style.RESET_ALL}\n")
            break

        except Exception as e:
            print(f"\n{Fore.RED}An error occurred: {e}{Style.RESET_ALL}")
            print(f"{Fore.YELLOW}Let's try that again...{Style.RESET_ALL}\n")

    print_disclaimer()

if __name__ == "__main__":
    main()
