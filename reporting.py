from datetime import datetime

class ReportGenerator:
    def __init__(self):
        pass
    
    def generate_assembly_report(self, start_date, end_date):
        report = []
        report.append("="*60)
        report.append("ОТЧЕТ ПО СБОРКЕ ПЛАТ")
        report.append("="*60)
        report.append(f"Период: {start_date} - {end_date}")
        report.append(f"Дата формирования: {datetime.now().strftime('%d.%m.%Y %H:%M')}")
        report.append("-"*60)
        report.append("Заказы за период:")
        report.append("1. ORD20240215001 - Плата управления - 10 шт - Завершен")
        report.append("2. ORD20240215002 - Блок питания - 5 шт - В процессе")
        report.append("-"*60)
        report.append("Итого заказов: 2")
        report.append("Завершено: 1")
        report.append("В процессе: 1")
        report.append("="*60)
        
        return "\n".join(report)
    
    def generate_inventory_report(self):
        report = []
        report.append("="*60)
        report.append("ОТЧЕТ ПО СКЛАДСКИМ ЗАПАСАМ")
        report.append("="*60)
        report.append(f"Дата: {datetime.now().strftime('%d.%m.%Y %H:%M')}")
        report.append("-"*60)
        report.append("ТОП-5 ИСПОЛЬЗУЕМЫХ КОМПОНЕНТОВ:")
        report.append("1. Резистор 10кОм - 1000 шт")
        report.append("2. Конденсатор 100нФ - 850 шт")
        report.append("3. Микроконтроллер ATmega328 - 45 шт")
        report.append("4. Транзистор BC547 - 300 шт")
        report.append("5. Светодиод красный - 500 шт")
        report.append("-"*60)
        report.append("КОМПОНЕНТЫ С НИЗКИМ ЗАПАСОМ:")
        report.append("! Микроконтроллер ATmega328 - осталось 45 (мин. 50)")
        report.append("! Разъем USB - осталось 12 (мин. 20)")
        report.append("="*60)
        
        return "\n".join(report)