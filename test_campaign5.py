import asyncio
import logging
import sys
from Campaign5.perlindungan_combo import PerlindunganComboCampaign, CampaignState

# Set up logging with UTF-8 encoding
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)

# Set console to UTF-8
if sys.platform.startswith('win'):
    import io
    import sys
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

def safe_print(text, max_length=100):
    """Safely print text that might contain emojis or other special characters"""
    try:
        print(str(text)[:max_length] + ('...' if len(str(text)) > max_length else ''))
    except UnicodeEncodeError:
        print(str(text).encode('ascii', 'replace').decode('ascii')[:max_length] + '...')

async def test_conversation_flow():
    campaign = PerlindunganComboCampaign()
    user_id = "test_user_123"
    
    # Start the conversation
    print("\n=== Starting conversation ===")
    
    try:
        # 1. Get initial message
        print("\n1. Getting initial message...")
        response = await campaign.process_message(user_id, "start")
        print("Initial response:")
        safe_print(response.get('response', 'No response'))
        
        # 2. User wants to learn more
        print("\n2. User selects 'Learn More'...")
        response = await campaign.process_message(user_id, "learn_more")
        print("Learn more response:")
        safe_print(response.get('response', 'No response'))
        
        # 3. User provides age when prompted
        print("\n3. User provides age...")
        response = await campaign.process_message(user_id, "25")
        print("Age response:")
        safe_print(response.get('response', 'No response'))
        
        # 4. User selects a package
        print("\n4. User selects package 2 (Gold)...")
        response = await campaign.process_message(user_id, "2")
        print("Package selection response:")
        safe_print(response.get('response', 'No response'))
        
        # 5. Print the full response for debugging
        print("\nFull response:")
        safe_print(response)
        
        # 6. Show the current state and user data
        print("\nCurrent state:")
        state = campaign.states.get(user_id)
        if state:
            print(f"- Current step: {state.current_step}")
            print(f"- User data: {state.user_data}")
        else:
            print("No state found for user")
            
    except Exception as e:
        print(f"\nError in test_conversation_flow: {str(e)}")
        import traceback
        print(f"Traceback: {traceback.format_exc()}")
        raise

if __name__ == "__main__":
    asyncio.run(test_conversation_flow())
