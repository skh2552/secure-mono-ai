import json
from pydantic import BaseModel, Field

# 1. СТВОРЮЄМО "ШАБЛОН ВІДПОВІДІ" (Це найважливіше у 2026 році)
# Ми змушуємо ШІ відповідати чітко за цією структурою, без зайвої "води"
class TransactionResult(BaseModel):
    category: str = Field(description="Категорія: Продукти, Транспорт, Розваги, Перекази")
    is_suspicious: bool = Field(description="True, якщо транзакція схожа на шахрайство")
    security_reason: str = Field(description="Пояснення для служби безпеки, якщо є ризик")

# 2. ГОЛОВНА ФУНКЦІЯ ШІ
def analyze_transaction(text: str, amount: float):
    # В реальному проєкті тут Antigravity підключить API Gemini або GPT.
    # Для портфоліо ми симулюємо те, як мислить ШІ:
    
    text_lower = text.lower()
    
    # Логіка кібербезпеки: якщо це криптобіржа або нічний переказ на величезну суму
    if "binance" in text_lower or amount > 50000:
        return TransactionResult(
            category="Крипто/Перекази",
            is_suspicious=True,
            security_reason="Критичний ризик: Аномально велика сума або невідомий крипто-шлюз."
        )
    
    # Звичайна транзакція
    return TransactionResult(
        category="Продукти" if "silpo" in text_lower else "Інше",
        is_suspicious=False,
        security_reason="Безпечна щоденна операція."
    )

# 3. ТЕСТУЄМО НАШ КОД
if __name__ == "__main__":
    print("🛡️ Система LLM Cyber-Guard запущена!\n")
    
    # 1. Програма зупиняється і чекає, поки ти введеш текст з клавіатури
    user_text = input("Введи опис транзакції (наприклад, 'Steam Games'): ")
    
    # 2. Програма чекає, поки ти введеш суму
    user_amount = float(input("Введи суму (наприклад, 1500.50): "))
    
    # 3. Ми беремо твої дані і відправляємо їх у нашу "митницю"
    result = analyze_transaction(user_text, user_amount)
    
    # 4. Виводимо результат на екран
    print("\n--- РЕЗУЛЬТАТ АНАЛІЗУ ---")
    print(result.model_dump_json(indent=2))