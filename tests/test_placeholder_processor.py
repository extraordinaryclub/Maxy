"""Unit tests for PlaceholderProcessor."""

import unittest
from bot.email.placeholder_processor import PlaceholderProcessor

class TestPlaceholderProcessor(unittest.TestCase):
    """Test cases for PlaceholderProcessor."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.processor = PlaceholderProcessor()
        
        self.sample_template = "Hi {name}, welcome to {event_name} on {date}!"
        self.sample_values = {
            'name': 'John Doe',
            'event_name': 'HackFest 2024',
            'date': 'March 15, 2024'
        }
    
    def test_extract_placeholders_basic(self):
        """Test basic placeholder extraction."""
        placeholders = self.processor.extract_placeholders(self.sample_template)
        
        expected = ['date', 'event_name', 'name']
        self.assertEqual(sorted(placeholders), expected)
    
    def test_extract_placeholders_empty(self):
        """Test placeholder extraction from template without placeholders."""
        template = "This is a template without any placeholders."
        placeholders = self.processor.extract_placeholders(template)
        
        self.assertEqual(placeholders, [])
    
    def test_extract_placeholders_duplicates(self):
        """Test placeholder extraction removes duplicates."""
        template = "Hi {name}, {name} is invited to {event_name}."
        placeholders = self.processor.extract_placeholders(template)
        
        expected = ['event_name', 'name']
        self.assertEqual(sorted(placeholders), expected)
    
    def test_extract_placeholders_with_context(self):
        """Test extracting placeholders with context information."""
        template = "Hi {name:title}, welcome to {event_name}!"
        placeholders = self.processor.extract_placeholders_with_context(template)
        
        self.assertEqual(len(placeholders), 2)
        
        # Check first placeholder
        name_placeholder = next(p for p in placeholders if p['name'] == 'name')
        self.assertEqual(name_placeholder['formatting'], 'title')
        self.assertEqual(name_placeholder['full_match'], '{name:title}')
        
        # Check second placeholder
        event_placeholder = next(p for p in placeholders if p['name'] == 'event_name')
        self.assertIsNone(event_placeholder['formatting'])
        self.assertEqual(event_placeholder['full_match'], '{event_name}')
    
    def test_validate_placeholders_all_present(self):
        """Test validation when all placeholders have values."""
        placeholders = ['name', 'event_name', 'date']
        missing = self.processor.validate_placeholders(placeholders, self.sample_values)
        
        self.assertEqual(missing, [])
    
    def test_validate_placeholders_missing(self):
        """Test validation when some placeholders are missing."""
        placeholders = ['name', 'event_name', 'date', 'location']
        missing = self.processor.validate_placeholders(placeholders, self.sample_values)
        
        self.assertEqual(missing, ['location'])
    
    def test_validate_placeholders_empty_values(self):
        """Test validation when some values are empty."""
        values = self.sample_values.copy()
        values['date'] = ''  # Empty value
        
        placeholders = ['name', 'event_name', 'date']
        missing = self.processor.validate_placeholders(placeholders, values)
        
        self.assertEqual(missing, ['date'])
    
    def test_fill_placeholders_basic(self):
        """Test basic placeholder filling."""
        result = self.processor.fill_placeholders(self.sample_template, self.sample_values)
        
        expected = "Hi John Doe, welcome to HackFest 2024 on March 15, 2024!"
        self.assertEqual(result, expected)
    
    def test_fill_placeholders_missing_values(self):
        """Test placeholder filling with missing values."""
        incomplete_values = {'name': 'John Doe', 'event_name': 'HackFest 2024'}
        result = self.processor.fill_placeholders(self.sample_template, incomplete_values)
        
        # Should leave unfilled placeholder as-is
        expected = "Hi John Doe, welcome to HackFest 2024 on {date}!"
        self.assertEqual(result, expected)
    
    def test_fill_placeholders_with_formatting(self):
        """Test placeholder filling with formatting options."""
        template = "Hi {name:upper}, welcome to {event_name:title}!"
        result = self.processor.fill_placeholders(template, self.sample_values)
        
        expected = "Hi JOHN DOE, welcome to Hackfest 2024!"
        self.assertEqual(result, expected)
    
    def test_formatting_upper(self):
        """Test upper case formatting."""
        result = self.processor._apply_formatting("hello world", "upper")
        self.assertEqual(result, "HELLO WORLD")
    
    def test_formatting_lower(self):
        """Test lower case formatting."""
        result = self.processor._apply_formatting("HELLO WORLD", "lower")
        self.assertEqual(result, "hello world")
    
    def test_formatting_title(self):
        """Test title case formatting."""
        result = self.processor._apply_formatting("hello world", "title")
        self.assertEqual(result, "Hello World")
    
    def test_formatting_capitalize(self):
        """Test capitalize formatting."""
        result = self.processor._apply_formatting("hello world", "capitalize")
        self.assertEqual(result, "Hello world")
    
    def test_formatting_truncate(self):
        """Test truncate formatting."""
        result = self.processor._apply_formatting("This is a long text", "truncate:10")
        self.assertEqual(result, "This is a ...")
    
    def test_formatting_currency(self):
        """Test currency formatting."""
        result = self.processor._apply_formatting("1000", "currency")
        self.assertEqual(result, "$1,000.00")
        
        result = self.processor._apply_formatting("1500.50", "currency")
        self.assertEqual(result, "$1,500.50")
    
    def test_formatting_date(self):
        """Test date formatting."""
        result = self.processor._format_date("2024-03-15", "month dd, yyyy")
        self.assertEqual(result, "March 15, 2024")
        
        result = self.processor._format_date("03/15/2024", "yyyy-mm-dd")
        self.assertEqual(result, "2024-03-15")
    
    def test_get_placeholder_suggestions(self):
        """Test getting placeholder suggestions."""
        suggestions = self.processor.get_placeholder_suggestions("ev")
        
        # Should include 'event_name'
        suggestion_names = [s['name'] for s in suggestions]
        self.assertIn('event_name', suggestion_names)
        
        # Check suggestion structure
        event_suggestion = next(s for s in suggestions if s['name'] == 'event_name')
        self.assertIn('description', event_suggestion)
        self.assertIn('example', event_suggestion)
        self.assertEqual(event_suggestion['example'], '{event_name}')
    
    def test_validate_template_syntax_valid(self):
        """Test template syntax validation for valid template."""
        valid, errors = self.processor.validate_template_syntax(self.sample_template)
        
        self.assertTrue(valid)
        self.assertEqual(errors, [])
    
    def test_validate_template_syntax_unmatched_braces(self):
        """Test template syntax validation for unmatched braces."""
        template = "Hi {name, welcome to {event_name}!"
        valid, errors = self.processor.validate_template_syntax(template)
        
        self.assertFalse(valid)
        self.assertTrue(any("Unmatched braces" in error for error in errors))
    
    def test_validate_template_syntax_empty_placeholder(self):
        """Test template syntax validation for empty placeholders."""
        template = "Hi {name}, welcome to {}!"
        valid, errors = self.processor.validate_template_syntax(template)
        
        self.assertFalse(valid)
        self.assertTrue(any("Empty placeholders" in error for error in errors))
    
    def test_validate_template_syntax_invalid_characters(self):
        """Test template syntax validation for invalid placeholder names."""
        template = "Hi {name with spaces}, welcome!"
        valid, errors = self.processor.validate_template_syntax(template)
        
        self.assertFalse(valid)
        self.assertTrue(any("Invalid placeholder name" in error for error in errors))
    
    def test_preview_filled_template(self):
        """Test generating template preview."""
        preview = self.processor.preview_filled_template(
            self.sample_template, 
            self.sample_values
        )
        
        self.assertIn('preview', preview)
        self.assertIn('total_placeholders', preview)
        self.assertIn('filled_placeholders', preview)
        self.assertIn('missing_placeholders', preview)
        self.assertIn('completion_percentage', preview)
        
        self.assertEqual(preview['total_placeholders'], 3)
        self.assertEqual(preview['filled_placeholders'], 3)
        self.assertEqual(preview['missing_placeholders'], [])
        self.assertEqual(preview['completion_percentage'], 100.0)
    
    def test_preview_filled_template_missing_values(self):
        """Test generating template preview with missing values."""
        incomplete_values = {'name': 'John Doe'}
        preview = self.processor.preview_filled_template(
            self.sample_template, 
            incomplete_values
        )
        
        self.assertEqual(preview['total_placeholders'], 3)
        self.assertEqual(preview['filled_placeholders'], 1)
        self.assertEqual(len(preview['missing_placeholders']), 2)
        self.assertAlmostEqual(preview['completion_percentage'], 33.33, places=1)
        
        # Check that missing placeholders are indicated
        self.assertIn('[EVENT_NAME]', preview['preview'])
        self.assertIn('[DATE]', preview['preview'])
    
    def test_get_placeholder_help_standard(self):
        """Test getting help for standard placeholder."""
        help_info = self.processor.get_placeholder_help('name')
        
        self.assertIsNotNone(help_info)
        self.assertEqual(help_info['name'], 'name')
        self.assertIn('description', help_info)
        self.assertTrue(help_info['is_standard'])
        self.assertEqual(help_info['example_usage'], '{name}')
    
    def test_get_placeholder_help_custom(self):
        """Test getting help for custom placeholder."""
        help_info = self.processor.get_placeholder_help('custom_field')
        
        self.assertIsNotNone(help_info)
        self.assertEqual(help_info['name'], 'custom_field')
        self.assertEqual(help_info['description'], 'Custom placeholder')
        self.assertFalse(help_info['is_standard'])
    
    def test_batch_process_templates(self):
        """Test batch processing multiple templates."""
        templates = [
            "Hi {name}!",
            "Welcome to {event_name}!",
            "Event date: {date}"
        ]
        
        results = self.processor.batch_process_templates(templates, self.sample_values)
        
        self.assertEqual(len(results), 3)
        
        # Check first result
        self.assertEqual(results[0]['filled'], "Hi John Doe!")
        self.assertTrue(results[0]['success'])
        
        # Check second result
        self.assertEqual(results[1]['filled'], "Welcome to HackFest 2024!")
        self.assertTrue(results[1]['success'])
        
        # Check third result
        self.assertEqual(results[2]['filled'], "Event date: March 15, 2024")
        self.assertTrue(results[2]['success'])
    
    def test_batch_process_templates_with_missing_values(self):
        """Test batch processing with some missing values."""
        templates = [
            "Hi {name}!",
            "Location: {location}"  # Missing value
        ]
        
        results = self.processor.batch_process_templates(templates, self.sample_values)
        
        self.assertEqual(len(results), 2)
        self.assertTrue(results[0]['success'])
        self.assertFalse(results[1]['success'])
        self.assertIn('location', results[1]['missing_placeholders'])

if __name__ == '__main__':
    unittest.main()