"""Database migrations for Email Assistant."""

import logging
import sqlite3
from typing import List, Tuple
from .database import email_db

logger = logging.getLogger(__name__)

class Migration:
    """Base migration class."""
    
    def __init__(self, version: int, description: str):
        self.version = version
        self.description = description
    
    def up(self, conn: sqlite3.Connection) -> None:
        """Apply migration."""
        raise NotImplementedError
    
    def down(self, conn: sqlite3.Connection) -> None:
        """Rollback migration."""
        raise NotImplementedError

class InitialMigration(Migration):
    """Initial database schema migration."""
    
    def __init__(self):
        super().__init__(1, "Initial email assistant schema")
    
    def up(self, conn: sqlite3.Connection) -> None:
        """Create initial tables."""
        # This is handled by EmailDatabase.setup_database()
        # but we can add any additional setup here
        logger.info("Initial migration applied")
    
    def down(self, conn: sqlite3.Connection) -> None:
        """Drop all tables."""
        conn.execute("DROP TABLE IF EXISTS email_logs")
        conn.execute("DROP TABLE IF EXISTS email_templates")
        logger.info("Initial migration rolled back")

class MigrationManager:
    """Manages database migrations."""
    
    def __init__(self):
        self.migrations: List[Migration] = [
            InitialMigration(),
        ]
    
    def get_current_version(self) -> int:
        """Get current database version."""
        try:
            with email_db.get_connection() as conn:
                # Create migrations table if it doesn't exist
                conn.execute('''
                    CREATE TABLE IF NOT EXISTS migrations (
                        version INTEGER PRIMARY KEY,
                        description TEXT NOT NULL,
                        applied_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                    )
                ''')
                
                cursor = conn.cursor()
                cursor.execute("SELECT MAX(version) FROM migrations")
                result = cursor.fetchone()
                return result[0] if result[0] is not None else 0
        except Exception as e:
            logger.error(f"Failed to get migration version: {str(e)}")
            return 0
    
    def apply_migrations(self) -> bool:
        """Apply pending migrations."""
        current_version = self.get_current_version()
        pending_migrations = [m for m in self.migrations if m.version > current_version]
        
        if not pending_migrations:
            logger.info("No pending migrations")
            return True
        
        try:
            with email_db.get_connection() as conn:
                for migration in pending_migrations:
                    logger.info(f"Applying migration {migration.version}: {migration.description}")
                    migration.up(conn)
                    
                    # Record migration
                    conn.execute(
                        "INSERT INTO migrations (version, description) VALUES (?, ?)",
                        (migration.version, migration.description)
                    )
                    
                logger.info(f"Applied {len(pending_migrations)} migrations")
                return True
        except Exception as e:
            logger.error(f"Migration failed: {str(e)}")
            return False
    
    def rollback_migration(self, target_version: int) -> bool:
        """Rollback to specific version."""
        current_version = self.get_current_version()
        
        if target_version >= current_version:
            logger.warning("Target version is not lower than current version")
            return False
        
        try:
            with email_db.get_connection() as conn:
                # Find migrations to rollback
                rollback_migrations = [
                    m for m in self.migrations 
                    if target_version < m.version <= current_version
                ]
                rollback_migrations.reverse()  # Rollback in reverse order
                
                for migration in rollback_migrations:
                    logger.info(f"Rolling back migration {migration.version}: {migration.description}")
                    migration.down(conn)
                    
                    # Remove migration record
                    conn.execute("DELETE FROM migrations WHERE version = ?", (migration.version,))
                
                logger.info(f"Rolled back {len(rollback_migrations)} migrations")
                return True
        except Exception as e:
            logger.error(f"Rollback failed: {str(e)}")
            return False

# Global migration manager
migration_manager = MigrationManager()