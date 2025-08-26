"""Unit tests for TemplateManager."""

import unittest
import asyncio
import tempfile
import os
from unittest.mock import patch, MagicMock
from bot.email.template_manager import TemplateManager
from bot.email.models import Template
from bot.email.database import EmailDatabase

class TestTemplateManager(unittest.TestCase):
    """Test cases for TemplateManager."""
    
    def setUp(self):
        """Set up test fixtures."""
        # Create temporary database for testing
        self.temp_db = tempfile.NamedTemporaryFile(delete=False)
        self.temp_db.close()
        
        # Mock the config to use temp database
        with patch('bot.email.database.Config') as mock_config:
            mock_config.EMAIL_DATABASE_PATH = self.temp_db.name
            self.test_db = EmailDatabase()
        
        # Create template manager with test database
        self.manager = TemplateManager()
        self.manager.db = self.test_db
        
        # Sample template data
        self.sample_template_data = {
            'category': 'sponsors',
            'name': 'first-touch',
            'subject': 'Partnership with {event_name}',
            'body': 'Hi {name},\n\nWe would love to partner for {event_name}.\n\nBest regards',
            'tone': 'formal'
        }
    
    def tearDown(self):
        """Clean up test fixtures."""
        # Remove temporary database file
        if os.path.exists(self.temp_db.name):
            os.unlink(self.temp_db.name)
    
    def test_add_template_success(self):
        """Test successfully adding a template."""
        async def run_test():
            template = await self.manager.add_template(**self.sample_template_data)
            
            self.assertIsNotNone(template)
            self.assertEqual(template.category, 'sponsors')
            self.assertEqual(template.name, 'first-touch')
            self.assertEqual(template.subject, 'Partnership with {event_name}')
            self.assertEqual(template.tone, 'formal')
            self.assertIn('name', template.placeholders)
            self.assertIn('event_name', template.placeholders)
        
        asyncio.run(run_test())
    
    def test_add_template_duplicate(self):
        """Test adding duplicate template."""
        async def run_test():
            # Add first template
            template1 = await self.manager.add_template(**self.sample_template_data)
            self.assertIsNotNone(template1)
            
            # Try to add duplicate
            template2 = await self.manager.add_template(**self.sample_template_data)
            self.assertIsNone(template2)
        
        asyncio.run(run_test())
    
    def test_add_template_invalid_data(self):
        """Test adding template with invalid data."""
        async def run_test():
            invalid_data = self.sample_template_data.copy()
            invalid_data['category'] = 'invalid_category'
            
            template = await self.manager.add_template(**invalid_data)
            self.assertIsNone(template)
        
        asyncio.run(run_test())
    
    def test_get_template_by_name(self):
        """Test retrieving template by category and name."""
        async def run_test():
            # Add template first
            added_template = await self.manager.add_template(**self.sample_template_data)
            self.assertIsNotNone(added_template)
            
            # Retrieve template
            retrieved_template = await self.manager.get_template('sponsors', 'first-touch')
            
            self.assertIsNotNone(retrieved_template)
            self.assertEqual(retrieved_template.name, 'first-touch')
            self.assertEqual(retrieved_template.category, 'sponsors')
        
        asyncio.run(run_test())
    
    def test_get_template_by_id(self):
        """Test retrieving template by ID."""
        async def run_test():
            # Add template first
            added_template = await self.manager.add_template(**self.sample_template_data)
            self.assertIsNotNone(added_template)
            
            # Retrieve by ID
            retrieved_template = await self.manager.get_template_by_id(added_template.id)
            
            self.assertIsNotNone(retrieved_template)
            self.assertEqual(retrieved_template.id, added_template.id)
            self.assertEqual(retrieved_template.name, added_template.name)
        
        asyncio.run(run_test())
    
    def test_get_template_not_found(self):
        """Test retrieving non-existent template."""
        async def run_test():
            template = await self.manager.get_template('sponsors', 'non-existent')
            self.assertIsNone(template)
            
            template_by_id = await self.manager.get_template_by_id('non-existent-id')
            self.assertIsNone(template_by_id)
        
        asyncio.run(run_test())
    
    def test_get_available_templates(self):
        """Test getting templates by category."""
        async def run_test():
            # Add multiple templates
            template1_data = self.sample_template_data.copy()
            template2_data = self.sample_template_data.copy()
            template2_data['name'] = 'follow-up'
            
            await self.manager.add_template(**template1_data)
            await self.manager.add_template(**template2_data)
            
            # Get templates by category
            templates = await self.manager.get_available_templates('sponsors')
            
            self.assertEqual(len(templates), 2)
            template_names = [t.name for t in templates]
            self.assertIn('first-touch', template_names)
            self.assertIn('follow-up', template_names)
        
        asyncio.run(run_test())
    
    def test_get_all_templates(self):
        """Test getting all templates."""
        async def run_test():
            # Add templates in different categories
            template1_data = self.sample_template_data.copy()
            template2_data = self.sample_template_data.copy()
            template2_data['category'] = 'judges'
            template2_data['name'] = 'initial-invite'
            
            await self.manager.add_template(**template1_data)
            await self.manager.add_template(**template2_data)
            
            # Get all templates
            all_templates = await self.manager.get_all_templates()
            
            self.assertEqual(len(all_templates), 2)
            categories = [t.category for t in all_templates]
            self.assertIn('sponsors', categories)
            self.assertIn('judges', categories)
        
        asyncio.run(run_test())
    
    def test_update_template(self):
        """Test updating template."""
        async def run_test():
            # Add template first
            template = await self.manager.add_template(**self.sample_template_data)
            self.assertIsNotNone(template)
            
            # Update template
            updates = {
                'subject': 'Updated Partnership with {event_name}',
                'tone': 'casual'
            }
            success = await self.manager.update_template(template.id, updates)
            self.assertTrue(success)
            
            # Verify update
            updated_template = await self.manager.get_template_by_id(template.id)
            self.assertEqual(updated_template.subject, 'Updated Partnership with {event_name}')
            self.assertEqual(updated_template.tone, 'casual')
        
        asyncio.run(run_test())
    
    def test_update_template_invalid(self):
        """Test updating template with invalid data."""
        async def run_test():
            # Add template first
            template = await self.manager.add_template(**self.sample_template_data)
            self.assertIsNotNone(template)
            
            # Try invalid update
            updates = {'tone': 'invalid_tone'}
            success = await self.manager.update_template(template.id, updates)
            self.assertFalse(success)
        
        asyncio.run(run_test())
    
    def test_delete_template(self):
        """Test deleting template."""
        async def run_test():
            # Add template first
            template = await self.manager.add_template(**self.sample_template_data)
            self.assertIsNotNone(template)
            
            # Delete template
            success = await self.manager.delete_template(template.id)
            self.assertTrue(success)
            
            # Verify deletion
            deleted_template = await self.manager.get_template_by_id(template.id)
            self.assertIsNone(deleted_template)
        
        asyncio.run(run_test())
    
    def test_clone_template(self):
        """Test cloning template."""
        async def run_test():
            # Add original template
            original = await self.manager.add_template(**self.sample_template_data)
            self.assertIsNotNone(original)
            
            # Clone template
            cloned = await self.manager.clone_template(original.id, 'cloned-template', 'casual')
            self.assertIsNotNone(cloned)
            
            # Verify clone
            self.assertNotEqual(cloned.id, original.id)
            self.assertEqual(cloned.name, 'cloned-template')
            self.assertEqual(cloned.tone, 'casual')
            self.assertEqual(cloned.subject, original.subject)
            self.assertEqual(cloned.body, original.body)
            self.assertEqual(cloned.category, original.category)
        
        asyncio.run(run_test())
    
    def test_search_templates(self):
        """Test searching templates."""
        async def run_test():
            # Add multiple templates
            template1_data = self.sample_template_data.copy()
            template2_data = self.sample_template_data.copy()
            template2_data['name'] = 'follow-up'
            template2_data['subject'] = 'Follow up on our partnership'
            
            await self.manager.add_template(**template1_data)
            await self.manager.add_template(**template2_data)
            
            # Search by subject content
            results = await self.manager.search_templates('partnership')
            self.assertEqual(len(results), 2)
            
            # Search by name
            results = await self.manager.search_templates('follow')
            self.assertEqual(len(results), 1)
            self.assertEqual(results[0].name, 'follow-up')
        
        asyncio.run(run_test())
    
    def test_get_template_suggestions(self):
        """Test getting template name suggestions."""
        async def run_test():
            # Add templates
            template1_data = self.sample_template_data.copy()
            template2_data = self.sample_template_data.copy()
            template2_data['name'] = 'first-reminder'
            
            await self.manager.add_template(**template1_data)
            await self.manager.add_template(**template2_data)
            
            # Get suggestions
            suggestions = await self.manager.get_template_suggestions('first')
            self.assertEqual(len(suggestions), 2)
            self.assertIn('first-touch', suggestions)
            self.assertIn('first-reminder', suggestions)
        
        asyncio.run(run_test())
    
    def test_validate_template_name(self):
        """Test template name validation."""
        async def run_test():
            # Add template first
            template = await self.manager.add_template(**self.sample_template_data)
            self.assertIsNotNone(template)
            
            # Test duplicate name
            valid, message = await self.manager.validate_template_name('sponsors', 'first-touch')
            self.assertFalse(valid)
            self.assertIn('already exists', message)
            
            # Test valid new name
            valid, message = await self.manager.validate_template_name('sponsors', 'new-template')
            self.assertTrue(valid)
            
            # Test invalid name format
            valid, message = await self.manager.validate_template_name('sponsors', 'invalid name!')
            self.assertFalse(valid)
            self.assertIn('can only contain', message)
        
        asyncio.run(run_test())
    
    def test_get_templates_by_category_dict(self):
        """Test getting templates organized by category."""
        async def run_test():
            # Add templates in different categories
            template1_data = self.sample_template_data.copy()
            template2_data = self.sample_template_data.copy()
            template2_data['category'] = 'judges'
            template2_data['name'] = 'initial-invite'
            
            await self.manager.add_template(**template1_data)
            await self.manager.add_template(**template2_data)
            
            # Get organized templates
            templates_dict = await self.manager.get_templates_by_category_dict()
            
            self.assertIn('sponsors', templates_dict)
            self.assertIn('judges', templates_dict)
            self.assertEqual(len(templates_dict['sponsors']), 1)
            self.assertEqual(len(templates_dict['judges']), 1)
        
        asyncio.run(run_test())
    
    def test_get_category_stats(self):
        """Test getting category statistics."""
        async def run_test():
            # Add templates with different tones
            template1_data = self.sample_template_data.copy()
            template2_data = self.sample_template_data.copy()
            template2_data['name'] = 'casual-template'
            template2_data['tone'] = 'casual'
            
            await self.manager.add_template(**template1_data)
            await self.manager.add_template(**template2_data)
            
            # Get stats
            stats = await self.manager.get_category_stats()
            
            self.assertIn('sponsors', stats)
            sponsors_stats = stats['sponsors']
            self.assertEqual(sponsors_stats['total_templates'], 2)
            self.assertEqual(sponsors_stats['tone_distribution']['formal'], 1)
            self.assertEqual(sponsors_stats['tone_distribution']['casual'], 1)
        
        asyncio.run(run_test())
    
    def test_bulk_import_templates(self):
        """Test bulk importing templates."""
        async def run_test():
            templates_data = [
                {
                    'category': 'sponsors',
                    'name': 'template1',
                    'subject': 'Subject 1',
                    'body': 'Body 1',
                    'tone': 'formal'
                },
                {
                    'category': 'judges',
                    'name': 'template2',
                    'subject': 'Subject 2',
                    'body': 'Body 2',
                    'tone': 'casual'
                }
            ]
            
            success_count, error_count, errors = await self.manager.bulk_import_templates(templates_data)
            
            self.assertEqual(success_count, 2)
            self.assertEqual(error_count, 0)
            self.assertEqual(len(errors), 0)
            
            # Verify templates were created
            all_templates = await self.manager.get_all_templates()
            self.assertEqual(len(all_templates), 2)
        
        asyncio.run(run_test())

if __name__ == '__main__':
    unittest.main()