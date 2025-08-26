"""Unit tests for Template data model."""

import unittest
from datetime import datetime
from bot.email.models import Template, TemplateCategory, TemplateTone
import json

class TestTemplateModel(unittest.TestCase):
    """Test cases for Template model."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.valid_template_data = {
            'id': 'test_template_123',
            'category': 'sponsors',
            'name': 'first-touch',
            'subject': 'Partnership Opportunity with {event_name}',
            'body': 'Hi {name},\n\nWe would love to partner with you for {event_name} on {date}.\n\nBest regards,\nTeam',
            'tone': 'formal'
        }
    
    def test_template_creation_valid(self):
        """Test creating a valid template."""
        template = Template(**self.valid_template_data)
        
        self.assertEqual(template.id, 'test_template_123')
        self.assertEqual(template.category, 'sponsors')
        self.assertEqual(template.name, 'first-touch')
        self.assertEqual(template.tone, 'formal')
        self.assertIsInstance(template.created_at, datetime)
        self.assertIsInstance(template.updated_at, datetime)
    
    def test_template_placeholder_extraction(self):
        """Test automatic placeholder extraction."""
        template = Template(**self.valid_template_data)
        
        expected_placeholders = ['date', 'event_name', 'name']
        self.assertEqual(sorted(template.placeholders), expected_placeholders)
    
    def test_template_validation_required_fields(self):
        """Test validation of required fields."""
        # Test missing ID
        invalid_data = self.valid_template_data.copy()
        invalid_data['id'] = ''
        with self.assertRaises(ValueError) as context:
            Template(**invalid_data)
        self.assertIn('Template ID is required', str(context.exception))
        
        # Test missing category
        invalid_data = self.valid_template_data.copy()
        invalid_data['category'] = ''
        with self.assertRaises(ValueError):
            Template(**invalid_data)
        
        # Test missing name
        invalid_data = self.valid_template_data.copy()
        invalid_data['name'] = ''
        with self.assertRaises(ValueError):
            Template(**invalid_data)
        
        # Test missing subject
        invalid_data = self.valid_template_data.copy()
        invalid_data['subject'] = ''
        with self.assertRaises(ValueError):
            Template(**invalid_data)
        
        # Test missing body
        invalid_data = self.valid_template_data.copy()
        invalid_data['body'] = ''
        with self.assertRaises(ValueError):
            Template(**invalid_data)
    
    def test_template_validation_invalid_category(self):
        """Test validation of invalid category."""
        invalid_data = self.valid_template_data.copy()
        invalid_data['category'] = 'invalid_category'
        
        with self.assertRaises(ValueError) as context:
            Template(**invalid_data)
        self.assertIn('Invalid category', str(context.exception))
    
    def test_template_validation_invalid_tone(self):
        """Test validation of invalid tone."""
        invalid_data = self.valid_template_data.copy()
        invalid_data['tone'] = 'invalid_tone'
        
        with self.assertRaises(ValueError) as context:
            Template(**invalid_data)
        self.assertIn('Invalid tone', str(context.exception))
    
    def test_template_validation_subject_length(self):
        """Test validation of subject length."""
        invalid_data = self.valid_template_data.copy()
        invalid_data['subject'] = 'x' * 201  # Too long
        
        with self.assertRaises(ValueError) as context:
            Template(**invalid_data)
        self.assertIn('Subject must be 200 characters or less', str(context.exception))
    
    def test_template_validation_body_length(self):
        """Test validation of body length."""
        invalid_data = self.valid_template_data.copy()
        invalid_data['body'] = 'x' * 10001  # Too long
        
        with self.assertRaises(ValueError) as context:
            Template(**invalid_data)
        self.assertIn('Body must be 10,000 characters or less', str(context.exception))
    
    def test_template_validation_name_format(self):
        """Test validation of template name format."""
        invalid_data = self.valid_template_data.copy()
        invalid_data['name'] = 'invalid name with spaces!'
        
        with self.assertRaises(ValueError) as context:
            Template(**invalid_data)
        self.assertIn('Template name can only contain', str(context.exception))
    
    def test_get_missing_placeholders(self):
        """Test getting missing placeholders."""
        template = Template(**self.valid_template_data)
        
        # Test with some values provided
        provided_values = {'name': 'John Doe', 'event_name': 'HackFest 2024'}
        missing = template.get_missing_placeholders(provided_values)
        self.assertEqual(missing, ['date'])
        
        # Test with all values provided
        provided_values['date'] = '2024-03-15'
        missing = template.get_missing_placeholders(provided_values)
        self.assertEqual(missing, [])
        
        # Test with empty values
        provided_values['date'] = ''
        missing = template.get_missing_placeholders(provided_values)
        self.assertEqual(missing, ['date'])
    
    def test_fill_placeholders(self):
        """Test filling placeholders with values."""
        template = Template(**self.valid_template_data)
        
        values = {
            'name': 'John Doe',
            'event_name': 'HackFest 2024',
            'date': 'March 15, 2024'
        }
        
        filled_template = template.fill_placeholders(values)
        
        # Check subject (contains event_name placeholder)
        self.assertIn('HackFest 2024', filled_template.subject)
        self.assertNotIn('{event_name}', filled_template.subject)
        
        # Check body (contains all placeholders)
        self.assertIn('John Doe', filled_template.body)
        self.assertIn('HackFest 2024', filled_template.body)
        self.assertIn('March 15, 2024', filled_template.body)
        self.assertNotIn('{name}', filled_template.body)
        self.assertNotIn('{event_name}', filled_template.body)
        self.assertNotIn('{date}', filled_template.body)
        
        # Filled template should have no placeholders
        self.assertEqual(len(filled_template.placeholders), 0)
    
    def test_template_preview(self):
        """Test template preview generation."""
        template = Template(**self.valid_template_data)
        preview = template.preview(max_body_length=50)
        
        self.assertIn(template.name, preview)
        self.assertIn(template.tone, preview)
        self.assertIn(template.subject, preview)
        self.assertIn('Hi {name}', preview)
    
    def test_to_dict_serialization(self):
        """Test template serialization to dictionary."""
        template = Template(**self.valid_template_data)
        data = template.to_dict()
        
        self.assertEqual(data['id'], template.id)
        self.assertEqual(data['category'], template.category)
        self.assertEqual(data['name'], template.name)
        self.assertEqual(data['subject'], template.subject)
        self.assertEqual(data['body'], template.body)
        self.assertEqual(data['tone'], template.tone)
        
        # Test placeholders are JSON serialized
        placeholders = json.loads(data['placeholders'])
        self.assertEqual(sorted(placeholders), sorted(template.placeholders))
        
        # Test datetime serialization
        self.assertIsInstance(data['created_at'], str)
        self.assertIsInstance(data['updated_at'], str)
    
    def test_from_dict_deserialization(self):
        """Test template deserialization from dictionary."""
        original_template = Template(**self.valid_template_data)
        data = original_template.to_dict()
        
        # Create new template from dictionary
        new_template = Template.from_dict(data)
        
        self.assertEqual(new_template.id, original_template.id)
        self.assertEqual(new_template.category, original_template.category)
        self.assertEqual(new_template.name, original_template.name)
        self.assertEqual(new_template.subject, original_template.subject)
        self.assertEqual(new_template.body, original_template.body)
        self.assertEqual(new_template.tone, original_template.tone)
        self.assertEqual(new_template.placeholders, original_template.placeholders)
    
    def test_create_new_template(self):
        """Test creating new template with auto-generated ID."""
        template = Template.create_new(
            category='sponsors',
            name='test-template',
            subject='Test Subject',
            body='Test Body',
            tone='casual'
        )
        
        self.assertTrue(template.id.startswith('sponsors_test-template_'))
        self.assertEqual(template.category, 'sponsors')
        self.assertEqual(template.name, 'test-template')
        self.assertEqual(template.tone, 'casual')
    
    def test_clone_template(self):
        """Test cloning a template."""
        original = Template(**self.valid_template_data)
        clone = original.clone(new_name='cloned-template', new_tone='casual')
        
        self.assertNotEqual(clone.id, original.id)
        self.assertEqual(clone.name, 'cloned-template')
        self.assertEqual(clone.tone, 'casual')
        self.assertEqual(clone.category, original.category)
        self.assertEqual(clone.subject, original.subject)
        self.assertEqual(clone.body, original.body)
        self.assertEqual(clone.placeholders, original.placeholders)
    
    def test_string_representations(self):
        """Test string representations of template."""
        template = Template(**self.valid_template_data)
        
        str_repr = str(template)
        self.assertIn('sponsors/first-touch', str_repr)
        self.assertIn('3 placeholders', str_repr)
        
        repr_str = repr(template)
        self.assertIn('Template(', repr_str)
        self.assertIn('sponsors', repr_str)
        self.assertIn('first-touch', repr_str)

if __name__ == '__main__':
    unittest.main()