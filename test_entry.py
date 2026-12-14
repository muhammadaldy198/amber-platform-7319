#!/usr/bin/env python3
"""
Test suite for the late excuse entry generator.
"""
import os
import tempfile
import unittest
from unittest.mock import patch
import main


class TestEntry(unittest.TestCase):
    """Test cases for entry generation."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.test_dir = tempfile.mkdtemp()
        
    def test_output_file_created(self):
        """Test that output file is created."""
        with patch('main.OUTPUT_DIR', self.test_dir):
            main.main()
            output_path = os.path.join(self.test_dir, "entry.txt")
            self.assertTrue(os.path.exists(output_path), "Output file should be created")
    
    def test_single_line(self):
        """Test that output contains exactly one line."""
        with patch('main.OUTPUT_DIR', self.test_dir):
            main.main()
            output_path = os.path.join(self.test_dir, "entry.txt")
            
            with open(output_path, "r", encoding="utf-8") as f:
                content = f.read()
            
            # Should not contain newlines (single line)
            self.assertNotIn('\n', content, "Output should be a single line without newlines")
            
            # Should have content
            self.assertGreater(len(content.strip()), 0, "Output should not be empty")
    
    def test_length_under_200_chars(self):
        """Test that the excuse is under 200 characters."""
        with patch('main.OUTPUT_DIR', self.test_dir):
            main.main()
            output_path = os.path.join(self.test_dir, "entry.txt")
            
            with open(output_path, "r", encoding="utf-8") as f:
                content = f.read()
            
            self.assertLess(len(content), 200, f"Excuse must be under 200 characters (got {len(content)})")
    
    def test_is_single_sentence(self):
        """Test that output is a single sentence."""
        with patch('main.OUTPUT_DIR', self.test_dir):
            main.main()
            output_path = os.path.join(self.test_dir, "entry.txt")
            
            with open(output_path, "r", encoding="utf-8") as f:
                content = f.read().strip()
            
            # Single sentence should end with punctuation
            self.assertTrue(content.endswith(('.', '!', '?')), "Sentence should end with proper punctuation")
            
            # Count sentence-ending punctuation (should be exactly 1)
            sentence_enders = content.count('.') + content.count('!') + content.count('?')
            self.assertEqual(sentence_enders, 1, f"Should have exactly one sentence (found {sentence_enders} sentence enders)")
    
    def test_excuse_content(self):
        """Test that the excuse constant is valid."""
        # Test the excuse directly
        excuse = main.EXCUSE
        
        # Length check
        self.assertLess(len(excuse), 200, f"Excuse must be under 200 characters (got {len(excuse)})")
        
        # No newlines
        self.assertNotIn('\n', excuse, "Excuse should not contain newlines")
        
        # Proper ending
        self.assertTrue(excuse.endswith(('.', '!', '?')), "Excuse should end with proper punctuation")
        
        # Single sentence
        sentence_enders = excuse.count('.') + excuse.count('!') + excuse.count('?')
        self.assertEqual(sentence_enders, 1, f"Should have exactly one sentence (found {sentence_enders} sentence enders)")


if __name__ == "__main__":
    unittest.main()
