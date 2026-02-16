import json
import os

class InventoryManager:
    def __init__(self, data_file='data/components.json'):
        self.data_file = data_file
        self.components = self.load_components()
    
    def load_components(self):
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except:
                return []
        return []
    
    def save_components(self):
        os.makedirs(os.path.dirname(self.data_file), exist_ok=True)
        with open(self.data_file, 'w', encoding='utf-8') as f:
            json.dump(self.components, f, ensure_ascii=False, indent=2)
    
    def add_component(self, component):
        self.components.append(component)
        self.save_components()
    
    def get_all_components(self):
        return self.components
    
    def update_quantity(self, comp_id, new_quantity):
        for comp in self.components:
            if comp['id'] == comp_id:
                comp['quantity'] = new_quantity
                comp['last_updated'] = 'now'
                self.save_components()
                return True
        return False
    
    def check_components(self, required_components):
        for req in required_components:
            found = False
            for comp in self.components:
                if comp['name'] == req['name']:
                    found = True
                    if comp['quantity'] < req['quantity']:
                        return False
                    break
            if not found:
                return False
        return True
    
    def check_low_stock(self):
        return [c for c in self.components if c['quantity'] <= c['min_stock']]
    
    def use_components(self, components_used):
        for used in components_used:
            for comp in self.components:
                if comp['name'] == used['name']:
                    comp['quantity'] -= used['quantity']
        self.save_components()