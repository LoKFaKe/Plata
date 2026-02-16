import json
import os
from datetime import datetime
import random

class QualityControl:
    def __init__(self, data_file='data/quality_logs.json'):
        self.data_file = data_file
        self.tests = self.load_tests()
    
    def load_tests(self):
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except:
                return []
        return []
    
    def save_tests(self):
        os.makedirs(os.path.dirname(self.data_file), exist_ok=True)
        with open(self.data_file, 'w', encoding='utf-8') as f:
            json.dump(self.tests, f, ensure_ascii=False, indent=2)
    
    def test_board(self, board_id, test_type='standard'):
        # Симуляция тестирования
        passed = random.random() > 0.2  # 80% успеха
        
        result = {
            'board_id': board_id,
            'test_type': test_type,
            'timestamp': datetime.now().isoformat(),
            'passed': passed,
            'errors': []
        }
        
        if not passed:
            possible_errors = [
                "Короткое замыкание",
                "Обрыв цепи",
                "Несоответствие номиналов",
                "Плохая пайка",
                "Смещение компонентов"
            ]
            result['errors'] = random.sample(possible_errors, random.randint(1, 2))
        
        self.tests.append(result)
        self.save_tests()
        return result
    
    def get_all_tests(self):
        return self.tests
    
    def get_tests_by_board(self, board_id):
        return [t for t in self.tests if t['board_id'] == board_id]
    
    def get_statistics(self):
        total = len(self.tests)
        passed = sum(1 for t in self.tests if t['passed'])
        
        return {
            'total': total,
            'passed': passed,
            'failed': total - passed,
            'success_rate': (passed / total * 100) if total > 0 else 0
        }