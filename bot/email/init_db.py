"""Database initialization for Email Assistant."""

import logging
import os
from config import Config
from .database import email_db
from .migrations import migration_manager

logger = logging.getLogger(__name__)

def ensure_data_directory():
    """Ensure the data directory exists."""
    data_dir = os.path.dirname(Config.EMAIL_DATABASE_PATH)
    if not os.path.exists(data_dir):
        os.makedirs(data_dir, exist_ok=True)
        logger.info(f"Created data directory: {data_dir}")

def initialize_email_database():
    """Initialize the email assistant database."""
    try:
        # Ensure data directory exists
        ensure_data_directory()
        
        # Setup database tables
        email_db.setup_database()
        
        # Apply any pending migrations
        migration_manager.apply_migrations()
        
        logger.info("Email Assistant database initialized successfully")
        return True
        
    except Exception as e:
        logger.error(f"Failed to initialize email database: {str(e)}")
        return False

def verify_database_integrity():
    """Verify database integrity and structure."""
    try:
        with email_db.get_connection() as conn:
            cursor = conn.cursor()
            
            # Check if required tables exist
            cursor.execute("""
                SELECT name FROM sqlite_master 
                WHERE type='table' AND name IN ('email_templates', 'email_logs')
            """)
            tables = [row[0] for row in cursor.fetchall()]
            
            required_tables = ['email_templates', 'email_logs']
            missing_tables = [table for table in required_tables if table not in tables]
            
            if missing_tables:
                logger.error(f"Missing required tables: {missing_tables}")
                return False
            
            # Check if required indexes exist
            cursor.execute("""
                SELECT name FROM sqlite_master 
                WHERE type='index' AND name LIKE 'idx_%'
            """)
            indexes = [row[0] for row in cursor.fetchall()]
            
            required_indexes = [
                'idx_templates_category',
                'idx_templates_name',
                'idx_logs_template',
                'idx_logs_status',
                'idx_logs_sent_at',
                'idx_logs_sent_by'
            ]
            
            missing_indexes = [idx for idx in required_indexes if idx not in indexes]
            if missing_indexes:
                logger.warning(f"Missing indexes (performance may be affected): {missing_indexes}")
            
            logger.info("Database integrity check passed")
            return True
            
    except Exception as e:
        logger.error(f"Database integrity check failed: {str(e)}")
        return False

def get_database_info():
    """Get database information and statistics."""
    try:
        with email_db.get_connection() as conn:
            cursor = conn.cursor()
            
            # Get table counts
            cursor.execute("SELECT COUNT(*) FROM email_templates")
            template_count = cursor.fetchone()[0]
            
            cursor.execute("SELECT COUNT(*) FROM email_logs")
            log_count = cursor.fetchone()[0]
            
            # Get database file size
            db_size = os.path.getsize(Config.EMAIL_DATABASE_PATH) if os.path.exists(Config.EMAIL_DATABASE_PATH) else 0
            
            return {
                'database_path': Config.EMAIL_DATABASE_PATH,
                'database_size_bytes': db_size,
                'template_count': template_count,
                'log_count': log_count,
                'migration_version': migration_manager.get_current_version()
            }
            
    except Exception as e:
        logger.error(f"Failed to get database info: {str(e)}")
        return None