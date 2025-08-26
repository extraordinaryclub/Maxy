"""Script to seed the database with comprehensive email templates."""

import asyncio
import logging
from .template_manager import template_manager
from .init_db import initialize_email_database
from .all_templates import get_complete_template_collection

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

async def seed_database():
    """Seed the database with all email templates."""
    try:
        # Initialize database
        logger.info("Initializing email database...")
        if not initialize_email_database():
            logger.error("Failed to initialize database")
            return False
        
        # Get all template seeds
        template_seeds = get_complete_template_collection()
        logger.info(f"Found {len(template_seeds)} templates to seed")
        
        # Show breakdown by category
        categories = {}
        for template in template_seeds:
            category = template['category']
            categories[category] = categories.get(category, 0) + 1
        
        logger.info("Templates by category:")
        for category, count in categories.items():
            logger.info(f"  - {category}: {count} templates")
        
        # Bulk import templates
        success_count, error_count, errors = await template_manager.bulk_import_templates(template_seeds)
        
        logger.info(f"Template seeding completed:")
        logger.info(f"  - Successfully imported: {success_count}")
        logger.info(f"  - Errors: {error_count}")
        
        if errors:
            logger.warning("Errors encountered:")
            for error in errors:
                logger.warning(f"  - {error}")
        
        return error_count == 0
        
    except Exception as e:
        logger.error(f"Failed to seed database: {str(e)}")
        return False

def main():
    """Main function to run the seeding process."""
    logger.info("Starting email template database seeding...")
    
    success = asyncio.run(seed_database())
    
    if success:
        logger.info("✅ Database seeding completed successfully!")
    else:
        logger.error("❌ Database seeding failed!")
        exit(1)

if __name__ == "__main__":
    main()