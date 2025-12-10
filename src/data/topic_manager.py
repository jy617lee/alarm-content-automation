import json
import os
from datetime import datetime
from typing import List, Dict, Optional

class TopicManager:
    def __init__(self, queue_file: str, processed_file: str):
        self.queue_file = queue_file
        self.processed_file = processed_file
        self.queue: List[Dict] = []
        self.processed: List[Dict] = []
        self._load_data()

    def _load_data(self):
        """Loads queue and processed topics from JSON files."""
        if os.path.exists(self.queue_file):
            with open(self.queue_file, 'r', encoding='utf-8') as f:
                self.queue = json.load(f)
        
        if os.path.exists(self.processed_file):
            with open(self.processed_file, 'r', encoding='utf-8') as f:
                self.processed = json.load(f)

    def get_next_topic(self) -> Optional[Dict]:
        """Returns the first unprocessed topic from the queue."""
        processed_ids = {item['id'] for item in self.processed}
        
        for topic in self.queue:
            if topic['id'] not in processed_ids:
                return topic
        return None

    def mark_as_processed(self, topic_id: str):
        """Marks a topic as processed and saves it to the processed file."""
        # Find the topic in the queue to get its details
        topic_to_mark = None
        for topic in self.queue:
            if topic['id'] == topic_id:
                topic_to_mark = topic
                break
        
        if topic_to_mark:
            processed_entry = {
                "id": topic_to_mark['id'],
                "topic": topic_to_mark['topic'],
                "processed_date": datetime.now().isoformat()
            }
            self.processed.append(processed_entry)
            self._save_processed()

    def _save_processed(self):
        """Saves the processed list to the JSON file."""
        with open(self.processed_file, 'w', encoding='utf-8') as f:
            json.dump(self.processed, f, ensure_ascii=False, indent=2)
