import json
import os
import unittest
from datetime import datetime
from unittest.mock import patch, mock_open
from src.data.topic_manager import TopicManager

class TestTopicManager(unittest.TestCase):
    def setUp(self):
        self.mock_queue_data = [
            {"id": "1", "topic": "Topic 1", "format": "text"},
            {"id": "2", "topic": "Topic 2", "format": "image"},
            {"id": "3", "topic": "Topic 3", "format": "video"}
        ]
        self.mock_processed_data = [
            {"id": "1", "topic": "Topic 1", "processed_date": "2023-01-01"}
        ]

    @patch("builtins.open", new_callable=mock_open)
    @patch("json.load")
    @patch("os.path.exists")
    def test_load_data(self, mock_exists, mock_json_load, mock_file):
        mock_exists.return_value = True
        mock_json_load.side_effect = [self.mock_queue_data, self.mock_processed_data]

        manager = TopicManager("queue.json", "processed.json")
        
        self.assertEqual(len(manager.queue), 3)
        self.assertEqual(len(manager.processed), 1)

    @patch("builtins.open", new_callable=mock_open)
    @patch("json.load")
    @patch("os.path.exists")
    def test_get_next_topic(self, mock_exists, mock_json_load, mock_file):
        mock_exists.return_value = True
        mock_json_load.side_effect = [self.mock_queue_data, self.mock_processed_data]

        manager = TopicManager("queue.json", "processed.json")
        next_topic = manager.get_next_topic()

        # Topic 1 is processed, so it should return Topic 2
        self.assertIsNotNone(next_topic)
        self.assertEqual(next_topic["id"], "2")
        self.assertEqual(next_topic["topic"], "Topic 2")

    @patch("builtins.open", new_callable=mock_open)
    @patch("json.load")
    @patch("json.dump")
    @patch("os.path.exists")
    def test_mark_as_processed(self, mock_exists, mock_dump, mock_json_load, mock_file):
        mock_exists.return_value = True
        mock_json_load.side_effect = [self.mock_queue_data, self.mock_processed_data]

        manager = TopicManager("queue.json", "processed.json")
        manager.mark_as_processed("2")

        # Verify processed list is updated in memory
        self.assertEqual(len(manager.processed), 2)
        self.assertEqual(manager.processed[-1]["id"], "2")
        
        # Verify json.dump was called to save the file
        self.assertTrue(mock_dump.called)

    @patch("builtins.open", new_callable=mock_open)
    @patch("json.load")
    @patch("os.path.exists")
    def test_all_topics_processed(self, mock_exists, mock_json_load, mock_file):
        mock_exists.return_value = True
        # All topics processed
        all_processed = [
            {"id": "1", "topic": "Topic 1"},
            {"id": "2", "topic": "Topic 2"},
            {"id": "3", "topic": "Topic 3"}
        ]
        mock_json_load.side_effect = [self.mock_queue_data, all_processed]

        manager = TopicManager("queue.json", "processed.json")
        next_topic = manager.get_next_topic()

        self.assertIsNone(next_topic)

if __name__ == '__main__':
    unittest.main()
