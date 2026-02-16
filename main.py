#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
PCB Assembly System - Приложение для управления сборкой печатных плат
Версия: 1.0.0
Автор: Ваше имя
Дата: 2024
"""

import os
import sys
import json
import time
import msvcrt
from datetime import datetime
from pathlib import Path

class PCBAssemblySystem:
    def __init__(self):
        # Определяем путь к данным относительно исполняемого файла
        if getattr(sys, 'frozen', False):
            # Если запущено как exe
            self.base_path = Path(sys.executable).parent
        else:
            # Если запущено как скрипт
            self.base_path = Path(__file__).parent.parent
        
        self.data_path = self.base_path / 'data'
        self.data_path.mkdir(exist_ok=True)
        
        self.orders_file = self.data_path / 'orders.json'
        self.components_file = self.data_path / 'components.json'
        self.quality_file = self.data_path / 'quality_logs.json'
        
        self.current_user = None
        self.users = {
            'admin': {'password': 'admin123', 'name': 'Администратор'},
            'operator': {'password': 'operator123', 'name': 'Оператор'},
            'engineer': {'password': 'engineer123', 'name': 'Инженер'}
        }
        
        # Инициализация данных
        self.orders = self.load_data(self.orders_file, [])
        self.components = self.load_data(self.components_file, self.get_default_components())
        self.quality_tests = self.load_data(self.quality_file, [])
    
    def get_default_components(self):
        """Возвращает тестовые компоненты по умолчанию"""
        return [
            {
                "id": "COMP001",
                "name": "Резистор 10кОм",
                "quantity": 1000,
                "min_stock": 200,
                "location": "Стеллаж A1",
                "supplier": "Чип и Дип"
            },
            {
                "id": "COMP002",
                "name": "Конденсатор 100нФ",
                "quantity": 850,
                "min_stock": 150,
                "location": "Стеллаж A2",
                "supplier": "Элеконд"
            },
            {
                "id": "COMP003",
                "name": "Микроконтроллер ATmega328",
                "quantity": 45,
                "min_stock": 50,
                "location": "Стеллаж B1",
                "supplier": "Microchip"
            }
        ]
    
    def load_data(self, file_path, default_value):
        """Загрузка данных из JSON файла"""
        try:
            if file_path.exists():
                with open(file_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
            else:
                # Если файл не существует, создаем с данными по умолчанию
                self.save_data(file_path, default_value)
                return default_value
        except Exception as e:
            self.log_error(f"Ошибка загрузки {file_path}: {e}")
            return default_value
    
    def save_data(self, file_path, data):
        """Сохранение данных в JSON файл"""
        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2, default=str)
            return True
        except Exception as e:
            self.log_error(f"Ошибка сохранения {file_path}: {e}")
            return False
    
    def log_error(self, message):
        """Запись ошибок в лог-файл"""
        log_file = self.data_path / 'error.log'
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        try:
            with open(log_file, 'a', encoding='utf-8') as f:
                f.write(f"[{timestamp}] {message}\n")
        except:
            pass
    
    def clear_screen(self):
        """Очистка экрана"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def print_header(self):
        """Вывод заголовка"""
        print("="*60)
        print("     СИСТЕМА УПРАВЛЕНИЯ СБОРКОЙ ПЛАТ (PCB ASSEMBLY)")
        print("="*60)
        print(f"Дата: {datetime.now().strftime('%d.%m.%Y %H:%M')}")
        if self.current_user:
            print(f"Пользователь: {self.users[self.current_user]['name']}")
        print("-"*60)
    
    def print_menu(self, title, options):
        """Вывод меню с опциями"""
        print(f"\n{title}")
        print("-"*40)
        for key, value in options.items():
            print(f"{key}. {value}")
        print("-"*40)
    
    def get_key(self):
        """Получение нажатой клавиши (для Windows)"""
        if os.name == 'nt':
            return msvcrt.getch().decode('utf-8', errors='ignore').strip()
        else:
            return input()[0]
    
    def login(self):
        """Авторизация пользователя"""
        attempts = 3
        while attempts > 0:
            self.clear_screen()
            self.print_header()
            print("\n=== АВТОРИЗАЦИЯ ===")
            print(f"Осталось попыток: {attempts}")
            print("-"*40)
            
            username = input("Логин: ").strip().lower()
            password = input("Пароль: ").strip()
            
            if username in self.users and self.users[username]['password'] == password:
                self.current_user = username
                print(f"\n✓ Добро пожаловать, {self.users[username]['name']}!")
                time.sleep(1)
                return True
            else:
                attempts -= 1
                print(f"\n✗ Неверный логин или пароль!")
                if attempts > 0:
                    print(f"Нажмите любую клавишу для продолжения...")
                    self.get_key()
        
        print("\n✗ Превышено количество попыток!")
        print("Нажмите любую клавишу для выхода...")
        self.get_key()
        return False
    
    def run(self):
        """Основной цикл приложения"""
        if not self.login():
            return
        
        while True:
            try:
                self.clear_screen()
                self.print_header()
                
                menu_options = {
                    '1': '📋 Управление сборкой',
                    '2': '📦 Склад компонентов',
                    '3': '✅ Контроль качества',
                    '4': '📊 Отчеты',
                    '5': '👤 Сменить пользователя',
                    '6': '❌ Выход'
                }
                
                self.print_menu("ГЛАВНОЕ МЕНЮ", menu_options)
                choice = input("Выберите действие: ").strip()
                
                if choice == '1':
                    self.assembly_menu()
                elif choice == '2':
                    self.inventory_menu()
                elif choice == '3':
                    self.quality_menu()
                elif choice == '4':
                    self.reports_menu()
                elif choice == '5':
                    if self.login():
                        continue
                    else:
                        break
                elif choice == '6':
                    if self.confirm_action("Выйти из системы"):
                        self.shutdown()
                        break
                else:
                    self.show_message("Неверный выбор!", 'error')
                    
            except KeyboardInterrupt:
                if self.confirm_action("Прервать выполнение"):
                    self.shutdown()
                    break
            except Exception as e:
                self.log_error(f"Критическая ошибка: {e}")
                self.show_message(f"Произошла ошибка: {e}", 'error')
    
    def confirm_action(self, action):
        """Запрос подтверждения действия"""
        print(f"\n⚠ Вы действительно хотите {action.lower()}? (y/n): ", end='')
        response = input().strip().lower()
        return response in ['y', 'yes', 'да', 'д']
    
    def show_message(self, message, type='info'):
        """Вывод сообщения с паузой"""
        symbols = {'info': 'ℹ', 'success': '✓', 'error': '✗', 'warning': '⚠'}
        symbol = symbols.get(type, 'ℹ')
        print(f"\n{symbol} {message}")
        print("\nНажмите любую клавишу для продолжения...")
        self.get_key()
    
    def assembly_menu(self):
        """Меню управления сборкой"""
        while True:
            self.clear_screen()
            self.print_header()
            
            menu_options = {
                '1': '➕ Создать заказ на сборку',
                '2': '📋 Просмотр активных заказов',
                '3': '▶ Начать сборку',
                '4': '✅ Завершить сборку',
                '5': '📜 История заказов',
                '6': '🔙 Вернуться в главное меню'
            }
            
            self.print_menu("УПРАВЛЕНИЕ СБОРКОЙ", menu_options)
            choice = input("Выберите действие: ").strip()
            
            if choice == '1':
                self.create_order()
            elif choice == '2':
                self.view_orders('active')
            elif choice == '3':
                self.start_assembly()
            elif choice == '4':
                self.complete_assembly()
            elif choice == '5':
                self.view_orders('all')
            elif choice == '6':
                break
            else:
                self.show_message("Неверный выбор!", 'error')
    
    def create_order(self):
        """Создание нового заказа"""
        self.clear_screen()
        self.print_header()
        print("\n📋 СОЗДАНИЕ НОВОГО ЗАКАЗА")
        print("-"*40)
        
        order = {
            'id': f"ORD{datetime.now().strftime('%Y%m%d%H%M%S')}",
            'date': datetime.now().isoformat(),
            'customer': input("Заказчик: ").strip(),
            'board_type': input("Тип платы: ").strip(),
            'quantity': self.get_int_input("Количество: ", 1, 10000),
            'components': [],
            'status': 'created',
            'operator': self.current_user,
            'notes': input("Примечания: ").strip()
        }
        
        print("\nДобавление компонентов (пустое название для завершения):")
        while True:
            print("-"*30)
            comp_name = input("Название компонента: ").strip()
            if not comp_name:
                break
            
            comp_qty = self.get_int_input(f"Количество для {comp_name}: ", 1, 10000)
            
            # Проверка наличия на складе
            available = self.check_component_availability(comp_name, comp_qty)
            if not available:
                if not self.confirm_action("продолжить без проверки наличия"):
                    continue
            
            order['components'].append({
                'name': comp_name,
                'quantity': comp_qty,
                'placed': 0
            })
        
        if order['components']:
            self.orders.append(order)
            self.save_data(self.orders_file, self.orders)
            self.show_message(f"Заказ {order['id']} успешно создан!", 'success')
        else:
            self.show_message("Заказ отменен (нет компонентов)", 'warning')
    
    def get_int_input(self, prompt, min_val=0, max_val=None):
        """Безопасный ввод целого числа"""
        while True:
            try:
                value = int(input(prompt).strip())
                if value < min_val:
                    print(f"Значение должно быть не меньше {min_val}")
                    continue
                if max_val and value > max_val:
                    print(f"Значение должно быть не больше {max_val}")
                    continue
                return value
            except ValueError:
                print("Пожалуйста, введите число")
    
    def check_component_availability(self, comp_name, required_qty):
        """Проверка наличия компонента на складе"""
        for comp in self.components:
            if comp['name'].lower() == comp_name.lower():
                return comp['quantity'] >= required_qty
        return False
    
    def view_orders(self, mode='active'):
        """Просмотр заказов"""
        self.clear_screen()
        self.print_header()
        
        if mode == 'active':
            title = "АКТИВНЫЕ ЗАКАЗЫ"
            filtered_orders = [o for o in self.orders if o['status'] in ['created', 'in_progress']]
        else:
            title = "ИСТОРИЯ ЗАКАЗОВ"
            filtered_orders = self.orders
        
        print(f"\n{title}")
        print("="*60)
        
        if not filtered_orders:
            print("Нет заказов для отображения")
        else:
            for order in filtered_orders:
                status_symbol = {
                    'created': '🕒',
                    'in_progress': '⚙',
                    'completed': '✅',
                    'quality_check': '🔍',
                    'shipped': '📦'
                }.get(order['status'], '📄')
                
                print(f"\n{status_symbol} Заказ: {order['id']}")
                print(f"   Заказчик: {order['customer']}")
                print(f"   Плата: {order['board_type']}")
                print(f"   Количество: {order['quantity']}")
                print(f"   Статус: {order['status']}")
                print(f"   Дата: {order['date'][:10]}")
                print("-"*40)
        
        print(f"\nВсего заказов: {len(filtered_orders)}")
        input("\nНажмите Enter для продолжения...")
    
    def start_assembly(self):
        """Начало сборки"""
        self.clear_screen()
        self.print_header()
        print("\n▶ НАЧАЛО СБОРКИ")
        print("-"*40)
        
        # Получаем заказы готовые к сборке
        ready_orders = [o for o in self.orders if o['status'] == 'created']
        
        if not ready_orders:
            self.show_message("Нет заказов готовых к сборке", 'warning')
            return
        
        print("Доступные заказы:")
        for i, order in enumerate(ready_orders, 1):
            print(f"{i}. {order['id']} - {order['board_type']} ({order['customer']})")
        
        try:
            choice = self.get_int_input("\nВыберите заказ: ", 1, len(ready_orders)) - 1
            order = ready_orders[choice]
            
            # Проверка наличия компонентов
            if self.check_order_components(order):
                # Резервируем компоненты
                self.reserve_components(order['components'])
                
                # Обновляем статус
                order['status'] = 'in_progress'
                order['start_date'] = datetime.now().isoformat()
                self.save_data(self.orders_file, self.orders)
                
                self.show_message(f"Заказ {order['id']} запущен в производство", 'success')
                
                # Запускаем симуляцию сборки
                self.simulate_assembly(order['id'])
            else:
                self.show_message("Недостаточно компонентов на складе!", 'error')
                
        except (ValueError, IndexError):
            self.show_message("Неверный выбор", 'error')
    
    def check_order_components(self, order):
        """Проверка наличия всех компонентов для заказа"""
        for comp in order['components']:
            if not self.check_component_availability(comp['name'], comp['quantity']):
                return False
        return True
    
    def reserve_components(self, components):
        """Резервирование компонентов со склада"""
        for req in components:
            for comp in self.components:
                if comp['name'].lower() == req['name'].lower():
                    comp['quantity'] -= req['quantity']
                    break
        self.save_data(self.components_file, self.components)
    
    def simulate_assembly(self, order_id):
        """Симуляция процесса сборки"""
        self.clear_screen()
        self.print_header()
        print(f"\n🔧 ПРОЦЕСС СБОРКИ ЗАКАЗА {order_id}")
        print("-"*40)
        
        stages = [
            ("Подготовка компонентов", 2),
            ("Установка SMD компонентов", 3),
            ("Пайка волной", 2),
            ("Установка выводных компонентов", 2),
            ("Мойка платы", 1),
            ("Сушка", 1),
            ("Визуальный контроль", 1)
        ]
        
        total_stages = len(stages)
        for i, (stage, duration) in enumerate(stages, 1):
            print(f"\n[{i}/{total_stages}] {stage}...")
            
            # Прогресс-бар
            for progress in range(0, 101, 20):
                bar = '█' * (progress // 10) + '░' * (10 - progress // 10)
                print(f"\r{bar} {progress}%", end='', flush=True)
                time.sleep(duration * 0.1)
            print()
        
        # Обновляем статус заказа
        for order in self.orders:
            if order['id'] == order_id:
                order['status'] = 'completed'
                order['completion_date'] = datetime.now().isoformat()
                break
        
        self.save_data(self.orders_file, self.orders)
        print(f"\n✅ Сборка заказа {order_id} завершена!")
        time.sleep(2)
    
    def complete_assembly(self):
        """Завершение сборки и передача в контроль качества"""
        self.clear_screen()
        self.print_header()
        print("\n✅ ЗАВЕРШЕНИЕ СБОРКИ")
        print("-"*40)
        
        in_progress = [o for o in self.orders if o['status'] == 'in_progress']
        
        if not in_progress:
            self.show_message("Нет заказов в процессе сборки", 'warning')
            return
        
        print("Заказы в процессе сборки:")
        for i, order in enumerate(in_progress, 1):
            print(f"{i}. {order['id']} - {order['board_type']}")
        
        try:
            choice = self.get_int_input("\nВыберите заказ для завершения: ", 1, len(in_progress)) - 1
            order = in_progress[choice]
            
            # Отправляем на контроль качества
            order['status'] = 'quality_check'
            order['qc_date'] = datetime.now().isoformat()
            self.save_data(self.orders_file, self.orders)
            
            self.show_message(f"Заказ {order['id']} отправлен на контроль качества", 'success')
            
        except (ValueError, IndexError):
            self.show_message("Неверный выбор", 'error')
    
    def inventory_menu(self):
        """Меню управления складом"""
        while True:
            self.clear_screen()
            self.print_header()
            
            menu_options = {
                '1': '📋 Просмотр компонентов',
                '2': '➕ Добавить компонент',
                '3': '✏ Обновить количество',
                '4': '⚠ Компоненты с низким запасом',
                '5': '📊 Статистика склада',
                '6': '🔙 Вернуться в главное меню'
            }
            
            self.print_menu("СКЛАД КОМПОНЕНТОВ", menu_options)
            choice = input("Выберите действие: ").strip()
            
            if choice == '1':
                self.view_components()
            elif choice == '2':
                self.add_component()
            elif choice == '3':
                self.update_component_quantity()
            elif choice == '4':
                self.view_low_stock()
            elif choice == '5':
                self.inventory_stats()
            elif choice == '6':
                break
            else:
                self.show_message("Неверный выбор!", 'error')
    
    def view_components(self):
        """Просмотр всех компонентов"""
        self.clear_screen()
        self.print_header()
        print("\nСПИСОК КОМПОНЕНТОВ")
        print("="*80)
        print(f"{'ID':<10} {'Название':<25} {'Кол-во':<10} {'Мин.':<8} {'Расположение':<15}")
        print("-"*80)
        
        for comp in sorted(self.components, key=lambda x: x['name']):
            status = "⚠" if comp['quantity'] <= comp['min_stock'] else " "
            print(f"{status} {comp['id']:<8} {comp['name']:<25} {comp['quantity']:<10} {comp['min_stock']:<8} {comp['location']:<15}")
        
        print("="*80)
        print(f"Всего компонентов: {len(self.components)}")
        input("\nНажмите Enter для продолжения...")
    
    def add_component(self):
        """Добавление нового компонента"""
        self.clear_screen()
        self.print_header()
        print("\n➕ ДОБАВЛЕНИЕ КОМПОНЕНТА")
        print("-"*40)
        
        # Генерация нового ID
        new_id = f"COMP{len(self.components)+1:03d}"
        
        component = {
            'id': new_id,
            'name': input("Название компонента: ").strip(),
            'quantity': self.get_int_input("Количество: ", 0),
            'min_stock': self.get_int_input("Минимальный запас: ", 1),
            'location': input("Место хранения: ").strip(),
            'supplier': input("Поставщик: ").strip(),
            'added_date': datetime.now().isoformat()
        }
        
        if component['name']:
            self.components.append(component)
            self.save_data(self.components_file, self.components)
            self.show_message(f"Компонент {component['name']} добавлен на склад", 'success')
        else:
            self.show_message("Название компонента не может быть пустым", 'error')
    
    def update_component_quantity(self):
        """Обновление количества компонента"""
        self.view_components()
        comp_id = input("\nВведите ID компонента: ").strip().upper()
        
        for comp in self.components:
            if comp['id'] == comp_id:
                print(f"\nТекущее количество {comp['name']}: {comp['quantity']}")
                new_qty = self.get_int_input("Новое количество: ", 0)
                comp['quantity'] = new_qty
                comp['last_updated'] = datetime.now().isoformat()
                self.save_data(self.components_file, self.components)
                self.show_message("Количество обновлено", 'success')
                return
        
        self.show_message("Компонент не найден", 'error')
    
    def view_low_stock(self):
        """Просмотр компонентов с низким запасом"""
        self.clear_screen()
        self.print_header()
        print("\n⚠ КОМПОНЕНТЫ С НИЗКИМ ЗАПАСОМ")
        print("="*60)
        
        low_stock = [c for c in self.components if c['quantity'] <= c['min_stock']]
        
        if low_stock:
            for comp in low_stock:
                deficit = comp['min_stock'] - comp['quantity']
                print(f"\n📦 {comp['name']}")
                print(f"   ID: {comp['id']}")
                print(f"   Текущий запас: {comp['quantity']}")
                print(f"   Минимальный запас: {comp['min_stock']}")
                print(f"   Дефицит: {deficit} шт.")
                print(f"   Расположение: {comp['location']}")
                print(f"   Поставщик: {comp['supplier']}")
                print("-"*40)
            
            print(f"\nВсего позиций с низким запасом: {len(low_stock)}")
        else:
            print("✓ Все компоненты в достаточном количестве")
        
        input("\nНажмите Enter для продолжения...")
    
    def inventory_stats(self):
        """Статистика по складу"""
        self.clear_screen()
        self.print_header()
        print("\n📊 СТАТИСТИКА СКЛАДА")
        print("="*40)
        
        total_items = len(self.components)
        total_quantity = sum(c['quantity'] for c in self.components)
        low_stock_count = len([c for c in self.components if c['quantity'] <= c['min_stock']])
        
        print(f"Всего наименований: {total_items}")
        print(f"Общее количество компонентов: {total_quantity}")
        print(f"Позиций с низким запасом: {low_stock_count}")
        
        if low_stock_count > 0:
            print(f"\n⚠ Рекомендуется пополнить запасы!")
        
        input("\nНажмите Enter для продолжения...")
    
    def quality_menu(self):
        """Меню контроля качества"""
        while True:
            self.clear_screen()
            self.print_header()
            
            menu_options = {
                '1': '🔍 Проверить плату',
                '2': '📋 Просмотр результатов тестов',
                '3': '📊 Статистика качества',
                '4': '🔙 Вернуться в главное меню'
            }
            
            self.print_menu("КОНТРОЛЬ КАЧЕСТВА", menu_options)
            choice = input("Выберите действие: ").strip()
            
            if choice == '1':
                self.test_board()
            elif choice == '2':
                self.view_test_results()
            elif choice == '3':
                self.quality_stats()
            elif choice == '4':
                break
            else:
                self.show_message("Неверный выбор!", 'error')
    
    def test_board(self):
        """Тестирование платы"""
        self.clear_screen()
        self.print_header()
        print("\n🔍 ТЕСТИРОВАНИЕ ПЛАТЫ")
        print("-"*40)
        
        # Получаем заказы ожидающие контроля качества
        qc_orders = [o for o in self.orders if o['status'] == 'quality_check']
        
        if qc_orders:
            print("Заказы ожидающие проверки:")
            for i, order in enumerate(qc_orders, 1):
                print(f"{i}. {order['id']} - {order['board_type']}")
            
            choice = self.get_int_input("\nВыберите заказ: ", 1, len(qc_orders)) - 1
            order = qc_orders[choice]
            board_id = order['id']
        else:
            board_id = input("ID платы (или нажмите Enter для отмены): ").strip()
            if not board_id:
                return
        
        test_types = ['1', '2', '3']
        print("\nТипы тестов:")
        print("1. Визуальный контроль")
        print("2. Электрический тест")
        print("3. Функциональный тест")
        
        test_choice = input("Выберите тип теста (1-3): ").strip()
        if test_choice not in test_types:
            self.show_message("Неверный выбор", 'error')
            return
        
        test_type_map = {'1': 'visual', '2': 'electrical', '3': 'functional'}
        test_type = test_type_map[test_choice]
        
        print("\nЗапуск тестирования...")
        time.sleep(1)
        
        # Симуляция тестирования
        import random
        passed = random.random() > 0.2  # 80% успеха
        
        result = {
            'board_id': board_id,
            'test_type': test_type,
            'timestamp': datetime.now().isoformat(),
            'passed': passed,
            'operator': self.current_user,
            'errors': []
        }
        
        if not passed:
            possible_errors = [
                "Короткое замыкание",
                "Обрыв цепи",
                "Несоответствие номиналов",
                "Плохая пайка",
                "Смещение компонентов",
                "Повреждение дорожек"
            ]
            result['errors'] = random.sample(possible_errors, random.randint(1, 2))
        
        self.quality_tests.append(result)
        self.save_data(self.quality_file, self.quality_tests)
        
        # Обновляем статус заказа
        for order in self.orders:
            if order['id'] == board_id:
                order['status'] = 'completed' if passed else 'failed'
                order['test_result'] = 'passed' if passed else 'failed'
                break
        
        self.save_data(self.orders_file, self.orders)
        
        # Вывод результатов
        print("\n" + "="*40)
        print("РЕЗУЛЬТАТЫ ТЕСТА")
        print("="*40)
        print(f"Плата: {board_id}")
        print(f"Тип теста: {test_type}")
        print(f"Результат: {'✅ ПРОЙДЕН' if passed else '❌ НЕ ПРОЙДЕН'}")
        
        if not passed:
            print("\nОбнаруженные ошибки:")
            for error in result['errors']:
                print(f"  • {error}")
        
        print("="*40)
        input("\nНажмите Enter для продолжения...")
    
    def view_test_results(self):
        """Просмотр результатов тестов"""
        self.clear_screen()
        self.print_header()
        print("\n📋 ИСТОРИЯ ТЕСТИРОВАНИЯ")
        print("="*70)
        print(f"{'Дата':<12} {'Плата':<20} {'Тип':<15} {'Результат':<10}")
        print("-"*70)
        
        for test in sorted(self.quality_tests, key=lambda x: x['timestamp'], reverse=True)[:20]:
            date = test['timestamp'][:10]
            result_symbol = '✅' if test['passed'] else '❌'
            print(f"{date:<12} {test['board_id']:<20} {test['test_type']:<15} {result_symbol}")
        
        print("="*70)
        print(f"Всего тестов: {len(self.quality_tests)}")
        input("\nНажмите Enter для продолжения...")
    
    def quality_stats(self):
        """Статистика по качеству"""
        self.clear_screen()
        self.print_header()
        print("\n📊 СТАТИСТИКА КАЧЕСТВА")
        print("="*40)
        
        total = len(self.quality_tests)
        if total == 0:
            print("Нет данных для анализа")
        else:
            passed = sum(1 for t in self.quality_tests if t['passed'])
            failed = total - passed
            success_rate = (passed / total) * 100
            
            print(f"Всего тестов: {total}")
            print(f"Успешно: {passed}")
            print(f"Неудачно: {failed}")
            print(f"Процент успеха: {success_rate:.1f}%")
            
            # Статистика по типам тестов
            print("\nПо типам тестов:")
            test_types = {}
            for test in self.quality_tests:
                tt = test['test_type']
                if tt not in test_types:
                    test_types[tt] = {'total': 0, 'passed': 0}
                test_types[tt]['total'] += 1
                if test['passed']:
                    test_types[tt]['passed'] += 1
            
            for tt, stats in test_types.items():
                rate = (stats['passed'] / stats['total']) * 100 if stats['total'] > 0 else 0
                print(f"  {tt}: {stats['passed']}/{stats['total']} ({rate:.1f}%)")
        
        input("\nНажмите Enter для продолжения...")
    
    def reports_menu(self):
        """Меню отчетов"""
        while True:
            self.clear_screen()
            self.print_header()
            
            menu_options = {
                '1': '📊 Отчет по сборке',
                '2': '📦 Отчет по компонентам',
                '3': '✅ Отчет по качеству',
                '4': '📤 Экспорт всех данных',
                '5': '🔙 Вернуться в главное меню'
            }
            
            self.print_menu("ОТЧЕТЫ", menu_options)
            choice = input("Выберите действие: ").strip()
            
            if choice == '1':
                self.assembly_report()
            elif choice == '2':
                self.components_report()
            elif choice == '3':
                self.quality_report()
            elif choice == '4':
                self.export_all_data()
            elif choice == '5':
                break
            else:
                self.show_message("Неверный выбор!", 'error')
    
    def assembly_report(self):
        """Отчет по сборке"""
        self.clear_screen()
        self.print_header()
        print("\n📊 ОТЧЕТ ПО СБОРКЕ")
        print("="*40)
        
        # Статистика по заказам
        total_orders = len(self.orders)
        completed = len([o for o in self.orders if o['status'] == 'completed'])
        in_progress = len([o for o in self.orders if o['status'] == 'in_progress'])
        created = len([o for o in self.orders if o['status'] == 'created'])
        
        print(f"Всего заказов: {total_orders}")
        print(f"Завершено: {completed}")
        print(f"В процессе: {in_progress}")
        print(f"Ожидают: {created}")
        
        if total_orders > 0:
            print(f"\nПроцент выполнения: {(completed/total_orders)*100:.1f}%")
        
        # Сохраняем отчет в файл
        filename = self.data_path / f"assembly_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(f"Отчет по сборке от {datetime.now().strftime('%d.%m.%Y %H:%M')}\n")
            f.write(f"Всего заказов: {total_orders}\n")
            f.write(f"Завершено: {completed}\n")
        
        print(f"\n📁 Отчет сохранен в: {filename}")
        input("\nНажмите Enter для продолжения...")
    
    def components_report(self):
        """Отчет по компонентам"""
        self.clear_screen()
        self.print_header()
        print("\n📦 ОТЧЕТ ПО КОМПОНЕНТАМ")
        print("="*40)
        
        total_types = len(self.components)
        total_quantity = sum(c['quantity'] for c in self.components)
        low_stock = len([c for c in self.components if c['quantity'] <= c['min_stock']])
        
        print(f"Всего типов компонентов: {total_types}")
        print(f"Общее количество: {total_quantity}")
        print(f"С низким запасом: {low_stock}")
        
        # Топ-5 компонентов
        print("\nТоп-5 компонентов по количеству:")
        top_components = sorted(self.components, key=lambda x: x['quantity'], reverse=True)[:5]
        for comp in top_components:
            print(f"  {comp['name']}: {comp['quantity']} шт.")
        
        input("\nНажмите Enter для продолжения...")
    
    def quality_report(self):
        """Отчет по качеству"""
        self.clear_screen()
        self.print_header()
        print("\n✅ ОТЧЕТ ПО КАЧЕСТВУ")
        print("="*40)
        
        total = len(self.quality_tests)
        if total == 0:
            print("Нет данных для отчета")
        else:
            passed = sum(1 for t in self.quality_tests if t['passed'])
            failed = total - passed
            
            print(f"Всего тестов: {total}")
            print(f"Успешно: {passed}")
            print(f"Неудачно: {failed}")
            print(f"Процент успеха: {(passed/total)*100:.1f}%")
            
            # Последние 5 тестов
            print("\nПоследние тесты:")
            for test in sorted(self.quality_tests, key=lambda x: x['timestamp'], reverse=True)[:5]:
                status = "✅" if test['passed'] else "❌"
                print(f"  {status} {test['board_id']} - {test['test_type']}")
        
        input("\nНажмите Enter для продолжения...")
    
    def export_all_data(self):
        """Экспорт всех данных"""
        self.clear_screen()
        self.print_header()
        print("\n📤 ЭКСПОРТ ДАННЫХ")
        print("-"*40)
        
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        export_file = self.data_path / f"backup_{timestamp}.json"
        
        data = {
            'orders': self.orders,
            'inventory': self.components,
            'quality_tests': self.quality_tests,
            'export_date': datetime.now().isoformat(),
            'version': '1.0.0'
        }
        
        if self.save_data(export_file, data):
            self.show_message(f"Данные экспортированы в {export_file.name}", 'success')
        else:
            self.show_message("Ошибка при экспорте данных", 'error')
    
    def shutdown(self):
        """Корректное завершение работы"""
        print("\n\n🔄 Завершение работы...")
        time.sleep(1)
        print("✓ Данные сохранены")
        print("✓ Система завершена")
        time.sleep(1)

def main():
    """Точка входа в приложение"""
    try:
        app = PCBAssemblySystem()
        app.run()
    except Exception as e:
        print(f"\n❌ Критическая ошибка: {e}")
        print("Приложение будет закрыто")
        input("\nНажмите Enter для выхода...")

if __name__ == "__main__":
    main()