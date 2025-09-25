import sys
import os
import logging

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Add the current directory to the path
current_dir = os.path.dirname(os.path.abspath(__file__))
if current_dir not in sys.path:
    sys.path.insert(0, current_dir)

try:
    # Try importing the module
    logger.info("Trying to import Campaign1.sgsa...")
    from Campaign1.sgsa import satu_gaji_satu_harapan_instance
    logger.info("Successfully imported satu_gaji_satu_harapan_instance")
    logger.info(f"Instance type: {type(satu_gaji_satu_harapan_instance)}")
    logger.info(f"Available methods: {[m for m in dir(satu_gaji_satu_harapan_instance) if not m.startswith('_')]}")
except Exception as e:
    logger.error(f"Error importing module: {str(e)}", exc_info=True)
