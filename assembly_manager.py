import json
import os
from datetime import datetime

class AssemblyManager:
    def __init__(self, data_file='data/orders.json'):
        self.data_file = data_file
        self.orders = self.load_orders()
    
    def load_orders(self):
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except:
                return []
        return []
    
    def save_orders(self):
        os.makedirs(os.path.dirname(self.data_file), exist_ok=True)
        with open(self.data_file, 'w', encoding='utf-8') as f:
            json.dump(self.orders, f, ensure_ascii=False, indent=2)
    
    def create_order(self, order):
        self.orders.append(order)
        self.save_orders()
        return order['id']
    
    def get_active_orders(self):
        return [o for o in self.orders if o['status'] in ['created', 'in_progress']]
    
    def get_orders_by_status(self, status):
        return [o for o in self.orders if o['status'] == status]
    
    def update_status(self, order_id, new_status):
        for order in self.orders:
            if order['id'] == order_id:
                order['status'] = new_status
                order['updated_at'] = datetime.now().isoformat()
                self.save_orders()
                return True
        return False
    
    def get_all_orders(self):
        return self.orders
    
    def update_component_placement(self, order_id, component_name, placed_qty):
        for order in self.orders:
            if order['id'] == order_id:
                for comp in order['components']:
                    if comp['name'] == component_name:
                        comp['placed'] = placed_qty
                        self.save_orders()
                        return True
        return False