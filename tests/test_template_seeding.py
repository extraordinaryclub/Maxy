"""Test template seeding and database functionality."""

import unittest
import asyncio
import tempfile
import os
from unittest.mock import patch
from bot.email.template_manager import TemplateManager
from bot.email.database import EmailDatabase
from bot.email.seed_templates import seed_database
from bot.email.all_templates import get_complete_template_collection

class TestTemplateSeeding(unittest.TestCase):
    """Test cases for template seeding functionality."""
    
    def setUp(self):
        """Set up test fixtures."""
        # Create temporary database for testing
        self.temp_db = tempfile.NamedTemporaryFile(delete=False)
        self.temp_db.close()
        
        # Mock the config to use temp database
        self.config_patcher = patch('bot.email.database.Config')
        self.mock_config = self.config_patcher.start()
        self.mock_config.EMAIL_DATABASE_PATH = self.temp_db.name
        
        # Also patch the init_db config
        self.init_config_patcher = patch('bot.email.init_db.Config')
        self.mock_init_config = self.init_config_patcher.start()
        self.mock_init_config.EMAIL_DATABASE_PATH = self.temp_db.name
        
        # Create fresh instances
        self.test_db = EmailDatabase()
        self.manager = TemplateManager()
        self.manager.db = self.test_db
    
    def tearDown(self):
        """Clean up test fixtures."""
        self.config_patcher.stop()
        self.init_config_patcher.stop()
        
        # Remove temporary database file
        if os.path.exists(self.temp_db.name):
            os.unlink(self.temp_db.name)
    
    def test_template_collection_structure(self):
        """Test that the template collection has the expected structure."""
        templates = get_complete_template_collection()
        
        # Should have templates
        self.assertGreater(len(templates), 0)
        
        # Check categories are present
        categories = set(t['category'] for t in templates)
        expected_categories = {'judges', 'sponsors', 'participants'}
        self.assertTrue(expected_categories.issubset(categories))
        
        # Check each template has required fields
        for template in templates:
            self.assertIn('category', template)
            self.assertIn('name', template)
            self.assertIn('subject', template)
            self.assertIn('body', template)
            self.assertIn('tone', template)
            
            # Check field types
            self.assertIsInstance(template['category'], str)
            self.assertIsInstance(template['name'], str)
            self.assertIsInstance(template['subject'], str)
            self.assertIsInstance(template['body'], str)
            self.assertIsInstance(template['tone'], str)
            
            # Check fields are not empty
            self.assertTrue(template['category'].strip())
            self.assertTrue(template['name'].strip())
            self.assertTrue(template['subject'].strip())
            self.assertTrue(template['body'].strip())
            self.assertTrue(template['tone'].strip())
    
    def test_template_placeholders(self):
        """Test that templates contain expected placeholders."""
        templates = get_complete_template_collection()
        
        # Common placeholders that should appear in templates
        common_placeholders = ['name', 'event_name', 'date', 'organization']
        
        placeholder_found = {placeholder: False for placeholder in common_placeholders}
        
        for template in templates:
            content = template['subject'] + ' ' + template['body']
            for placeholder in common_placeholders:
                if f'{{{placeholder}}}' in content:
                    placeholder_found[placeholder] = True
        
        # At least some common placeholders should be found
        found_count = sum(placeholder_found.values())
        self.assertGreater(found_count, 0, "No common placeholders found in templates")
    
    def test_seed_database_functionality(self):
        """Test the database seeding functionality."""
        async def run_test():
            # Seed the database
            success = await seed_database()
            self.assertTrue(success, "Database seeding should succeed")
            
            # Verify templates were created
            all_templates = await self.manager.get_all_templates()
            self.assertGreater(len(all_templates), 0, "Should have templates after seeding")
            
            # Check specific categories
            judges_templates = await self.manager.get_available_templates('judges')
            sponsors_templates = await self.manager.get_available_templates('sponsors')
            participants_templates = await self.manager.get_available_templates('participants')
            
            self.assertGreater(len(judges_templates), 0, "Should have judge templates")
            self.assertGreater(len(sponsors_templates), 0, "Should have sponsor templates")
            self.assertGreater(len(participants_templates), 0, "Should have participant templates")
            
            # Test specific template retrieval
            judge_invite = await self.manager.get_template('judges', 'initial-invite')
            self.assertIsNotNone(judge_invite, "Should find judge initial-invite template")
            self.assertEqual(judge_invite.category, 'judges')
            self.assertEqual(judge_invite.name, 'initial-invite')
            
            sponsor_first = await self.manager.get_template('sponsors', 'first-touch')
            self.assertIsNotNone(sponsor_first, "Should find sponsor first-touch template")
            self.assertEqual(sponsor_first.category, 'sponsors')
            self.assertEqual(sponsor_first.name, 'first-touch')
        
        # Patch the template_manager import in seed_templates
        with patch('bot.email.seed_templates.template_manager', self.manager):
            asyncio.run(run_test())
    
    def test_template_categories_coverage(self):
        """Test that we have good coverage of template categories."""
        templates = get_complete_template_collection()
        
        # Count templates by category
        category_counts = {}
        for template in templates:
            category = template['category']
            category_counts[category] = category_counts.get(category, 0) + 1
        
        # Should have multiple templates per category
        for category, count in category_counts.items():
            self.assertGreaterEqual(count, 3, f"Category '{category}' should have at least 3 templates")
    
    def test_template_tone_variety(self):
        """Test that templates have variety in tones."""
        templates = get_complete_template_collection()
        
        tones = set(t['tone'] for t in templates)
        
        # Should have multiple tones
        self.assertGreaterEqual(len(tones), 2, "Should have variety in template tones")
        
        # Should include common tones
        expected_tones = {'formal', 'casual'}
        self.assertTrue(expected_tones.intersection(tones), "Should include formal and/or casual tones")

if __name__ == '__main__':
    unittest.main()